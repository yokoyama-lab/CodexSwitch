import argparse
import sys
import re
from cx_switch.manager import CodexManager

def main():
    parser = argparse.ArgumentParser(
        prog="cx-switch",
        description="Switch authentication profiles via symbolic links."
    )
    
    parser.add_argument(
        "suffix", 
        nargs="?", 
        help="Profile suffix (e.g., A, B, C) to switch to."
    )
    
    parser.add_argument(
        "-l", "--list", 
        action="store_true", 
        help="List all available profiles."
    )
    
    parser.add_argument(
        "-c", "--current", 
        action="store_true", 
        help="Show current active profile."
    )

    args = parser.parse_args()
    manager = CodexManager()

    if args.list:
        profiles = manager.get_available_profiles()
        if not profiles:
            print(f"No profiles found in {manager.codex_dir}")
            return
        
        suffix, current_file = manager.get_current_profile_info()
        print(f"Available profiles in {manager.codex_dir}:")
        for p in profiles:
            match = re.search(r"-([^-.]+)\.json$", p.name)
            p_suffix = match.group(1) if match else "Unknown"
            
            is_active = "*" if p.name == current_file else " "
            print(f"{is_active} {p_suffix:10} ({p.name})")
        return

    if args.suffix:
        try:
            target_name = manager.switch_to(args.suffix)
            print(f"Switched to profile: {args.suffix} ({target_name})")
        except Exception as e:
            print(f"Error: {e}", file=sys.stderr)
            sys.exit(1)
        return

    # Default action: show current profile
    suffix, filename = manager.get_current_profile_info()
    if suffix:
        print(f"Current Profile: {suffix} ({filename})")
    else:
        print("No active profile linked.")
        if not args.current:
            parser.print_help()

if __name__ == "__main__":
    main()
