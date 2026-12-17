"""Shared input-validation, resource-cap, and atomic-file security helpers."""

import os
import re
import tempfile
import zipfile

MAX_PDF_BYTES = 200 * 1024 * 1024  # 200 MB
MAX_IMAGE_BYTES = 50 * 1024 * 1024  # 50 MB
MAX_DOCX_BYTES = 50 * 1024 * 1024  # 50 MB
MAX_RENDER_SCALE = 8.0
MAX_RENDER_PIXELS = 4096 * 4096  # 16.7 megapixels


def is_unc_or_device_path(path):
    """Return True if path is a Windows UNC network path or device path."""
    if not isinstance(path, str):
        return True
    stripped = path.strip()
    return stripped.startswith("\\\\") or stripped.startswith("//")


def validate_local_file_path(path, allowed_extensions=None, max_bytes=None, reject_symlink=False):
    """Validate that a path points to a local regular file within policy limits."""
    if not path or not isinstance(path, str):
        raise ValueError("File path is empty or invalid.")

    if is_unc_or_device_path(path):
        raise ValueError("Network (UNC) and device paths are not allowed in offline mode.")

    norm_path = os.path.abspath(os.path.normpath(path))

    if reject_symlink and os.path.islink(norm_path):
        raise ValueError("Symbolic links are not permitted for this operation.")

    if not os.path.isfile(norm_path):
        raise FileNotFoundError(f"File not found: {norm_path}")

    if allowed_extensions is not None:
        ext = os.path.splitext(norm_path)[1].lower()
        allowed = {e.lower() for e in allowed_extensions}
        if ext not in allowed:
            raise ValueError(f"Unsupported file type '{ext}'. Allowed: {sorted(allowed)}")

    if max_bytes is not None:
        size = os.path.getsize(norm_path)
        if size > max_bytes:
            mb = max_bytes / (1024 * 1024)
            raise ValueError(f"File exceeds maximum allowed size of {mb:.0f} MB.")

    return norm_path


def compute_safe_render_scale(
    page_width,
    page_height,
    target_height,
    max_scale=MAX_RENDER_SCALE,
    max_pixels=MAX_RENDER_PIXELS,
):
    """Compute a bounded positive render scale, preventing zero-division and OOM."""
    if page_width <= 0 or page_height <= 0:
        raise ValueError("Invalid PDF page dimensions (width and height must be positive).")

    safe_target = max(1.0, float(target_height))
    scale = min(float(max_scale), safe_target / float(page_height))

    area = float(page_width) * float(page_height)
    max_area_scale = (float(max_pixels) / area) ** 0.5
    scale = min(scale, max_area_scale)

    return max(0.05, scale)


def atomic_write_bytes(target_path, data):
    """Atomically write bytes to target_path via temp file + fsync + os.replace."""
    if is_unc_or_device_path(target_path):
        raise ValueError("Refusing to write to a UNC or device path.")

    norm_target = os.path.abspath(os.path.normpath(target_path))
    if os.path.islink(norm_target):
        raise ValueError("Refusing to overwrite a symbolic link.")

    target_dir = os.path.dirname(norm_target) or "."
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=target_dir,
            prefix=".pdfcmd_",
            suffix=".tmp",
            delete=False,
        ) as tmp_file:
            tmp_path = tmp_file.name
            tmp_file.write(data)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())

        os.replace(tmp_path, norm_target)
        tmp_path = None
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass


def resolve_non_clobber_path(save_dir, base_name, ext=".pdf", reserved=None):
    """Return a non-existing, non-symlink output path inside save_dir."""
    safe_base = os.path.basename(base_name).strip() or "output"
    reserved_set = {os.path.normcase(os.path.abspath(p)) for p in (reserved or ())}
    save_root = os.path.abspath(save_dir)

    candidate = os.path.join(save_root, f"{safe_base}{ext}")
    counter = 1
    while (
        os.path.exists(candidate)
        or os.path.islink(candidate)
        or os.path.normcase(candidate) in reserved_set
    ):
        candidate = os.path.join(save_root, f"{safe_base} ({counter}){ext}")
        counter += 1

    return candidate


_BLOCKED_REL_TYPES = (
    "attachedTemplate",
    "oleObject",
    "frame",
    "subDocument",
)


_REL_TAG_RE = re.compile(r"<Relationship\b([^>]*)/?>", re.IGNORECASE | re.DOTALL)
_ATTR_RE = re.compile(r'(\w+)\s*=\s*["\']([^"\']*)["\']')


def _iter_relationship_attrs(raw_xml):
    """Safely extract attribute dicts from OOXML <Relationship> tags without XML entity expansion."""
    upper_head = raw_xml[:4096].upper()
    if b"<!DOCTYPE" in upper_head or b"<!ENTITY" in upper_head:
        raise ValueError("Blocked XML DTD/ENTITY declaration in .docx relationship manifest.")

    text = raw_xml.decode("utf-8", errors="replace")
    for match in _REL_TAG_RE.finditer(text):
        yield dict(_ATTR_RE.findall(match.group(1)))


def validate_docx_archive(filepath, max_bytes=MAX_DOCX_BYTES):
    """Validate a .docx file before passing it to Microsoft Word COM automation."""
    norm_path = validate_local_file_path(
        filepath,
        allowed_extensions={".docx"},
        max_bytes=max_bytes,
        reject_symlink=True,
    )

    if not zipfile.is_zipfile(norm_path):
        raise ValueError("File is not a valid .docx (OOXML ZIP) archive.")

    with zipfile.ZipFile(norm_path, "r") as zf:
        names = zf.namelist()
        lower_names = {n.lower() for n in names}

        if "[content_types].xml" not in lower_names:
            raise ValueError("File is missing required OOXML [Content_Types].xml.")

        for name in names:
            lname = name.lower()
            if "vbaproject.bin" in lname or lname.endswith(".bin"):
                raise ValueError("Macro-enabled or embedded binary OOXML content is blocked.")

        for name in names:
            if name.lower().endswith(".rels"):
                info = zf.getinfo(name)
                if info.file_size > 2 * 1024 * 1024:
                    raise ValueError("OOXML relationship manifest exceeds safe size limit.")
                raw_xml = zf.read(name)
                for attrs in _iter_relationship_attrs(raw_xml):
                    if attrs.get("TargetMode", "").lower() == "external":
                        rel_type = attrs.get("Type", "")
                        target = attrs.get("Target", "")
                        if any(b.lower() in rel_type.lower() for b in _BLOCKED_REL_TYPES) or is_unc_or_device_path(target):
                            raise ValueError(
                                "Blocked external template/OLE/UNC relationship in .docx file."
                            )

    return norm_path
