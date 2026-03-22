import os
import pathlib
import re
from typing import List, Optional, Tuple

class CodexManager:
    def __init__(self, codex_dir: Optional[str] = None, link_name: Optional[str] = None):
        # Configuration via environment variables or defaults
        self.codex_dir = pathlib.Path(
            codex_dir or os.getenv("CODEX_DIR") or pathlib.Path.home() / ".codex"
        ).expanduser().resolve()
        
        self.link_name = link_name or os.getenv("CODEX_AUTH_LINK") or "auth.json"
        self.auth_link = self.codex_dir / self.link_name

    def get_available_profiles(self) -> List[pathlib.Path]:
        """Find all files matching auth-*-SUFFIX.json"""
        if not self.codex_dir.exists():
            return []
        
        # Pattern: auth-*-SUFFIX.json
        # We look for files that end with -[suffix].json
        profiles = []
        for f in self.codex_dir.glob("auth-*.json"):
            if f.is_file() and not f.is_symlink():
                profiles.append(f)
        return sorted(profiles)

    def get_current_profile_info(self) -> Tuple[Optional[str], Optional[str]]:
        """Returns (suffix, filename) of the current linked profile"""
        if not self.auth_link.is_symlink():
            return None, None
        
        try:
            target = self.auth_link.readlink()
            # If it's a relative symlink, resolve it relative to the link's parent
            if not target.is_absolute():
                target = (self.auth_link.parent / target).resolve()
            
            # Extract suffix: auth-name-SUFFIX.json
            match = re.search(r"-([^-.]+)\.json$", target.name)
            suffix = match.group(1) if match else "Unknown"
            return suffix, target.name
        except Exception:
            return None, None

    def switch_to(self, suffix: str) -> str:
        """Switch the symlink to the profile matching the suffix"""
        if not self.codex_dir.exists():
            raise FileNotFoundError(f"Directory not found: {self.codex_dir}")

        # Find exact match for -SUFFIX.json
        pattern = f"*-{suffix}.json"
        matches = [f for f in self.get_available_profiles() if f.name.endswith(f"-{suffix}.json")]

        if not matches:
            raise ValueError(f"No profile found with suffix: {suffix}")
        
        target_file = matches[0]

        # Use relative symlink for portability
        if self.auth_link.exists() or self.auth_link.is_symlink():
            self.auth_link.unlink()

        # Create relative path from the link to the target
        relative_target = target_file.name # They are in the same directory
        self.auth_link.symlink_to(relative_target)
        
        return target_file.name
