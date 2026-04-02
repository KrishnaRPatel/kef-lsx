#!/usr/bin/env python3
"""KEF LSX Control - Command line tool for KEF LSX first generation speakers."""

import asyncio
import sys
import argparse
from aiokef import AsyncKefSpeaker

# Default IP - change this or use --host
DEFAULT_HOST = "192.168.1.186"
DEFAULT_PORT = 50001

class Colors:
    """ANSI color codes for terminal output."""
    RED = '\033[0;31m'
    GREEN = '\033[0;32m'
    YELLOW = '\033[1;33m'
    NC = '\033[0m'  # No Color


def get_speaker(host, port):
    """Create speaker instance."""
    return AsyncKefSpeaker(host, port)


async def cmd_on(args):
    """Turn speakers on."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.turn_on()
        print(f"{Colors.GREEN}✓ Speakers turned on{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_off(args):
    """Turn speakers off (standby)."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.turn_off()
        print(f"{Colors.GREEN}✓ Speakers turned off (standby){Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_source(args):
    """Change input source."""
    if not args.source_name:
        print(f"{Colors.RED}✗ Source name required{Colors.NC}")
        print("Valid sources: wifi, bluetooth, aux, optical, usb")
        sys.exit(1)
    
    source_map = {
        'wifi': 'Wifi',
        'bluetooth': 'Bluetooth',
        'aux': 'Aux',
        'optical': 'Optical',
        'usb': 'Usb'
    }
    
    source_name = args.source_name.lower()
    if source_name not in source_map:
        print(f"{Colors.RED}✗ Invalid source: {args.source_name}{Colors.NC}")
        print("Valid sources: wifi, bluetooth, aux, optical, usb")
        sys.exit(1)
    
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.set_source(source_map[source_name])
        print(f"{Colors.GREEN}✓ Source changed to {source_name}{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_volume(args):
    """Set volume."""
    if args.level is None:
        print(f"{Colors.RED}✗ Volume level required (0-100){Colors.NC}")
        sys.exit(1)
    
    if not 0 <= args.level <= 100:
        print(f"{Colors.RED}✗ Volume must be between 0 and 100{Colors.NC}")
        sys.exit(1)
    
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.set_volume(args.level / 100)
        print(f"{Colors.GREEN}✓ Volume set to {args.level}{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_vol_up(args):
    """Increase volume."""
    amount = args.amount if args.amount is not None else 5
    
    speaker = get_speaker(args.host, args.port)
    try:
        current = await speaker.get_volume()
        if current is None:
            print(f"{Colors.RED}✗ Could not get current volume{Colors.NC}")
            sys.exit(1)
        current_pct = round(current * 100)
        new_pct = min(100, current_pct + amount)
        await speaker.set_volume(new_pct / 100)
        print(f"{Colors.GREEN}✓ Volume increased from {current_pct} to {new_pct}{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_vol_down(args):
    """Decrease volume."""
    amount = args.amount if args.amount is not None else 5
    
    speaker = get_speaker(args.host, args.port)
    try:
        current = await speaker.get_volume()
        if current is None:
            print(f"{Colors.RED}✗ Could not get current volume{Colors.NC}")
            sys.exit(1)
        current_pct = round(current * 100)
        new_pct = max(0, current_pct - amount)
        await speaker.set_volume(new_pct / 100)
        print(f"{Colors.GREEN}✓ Volume decreased from {current_pct} to {new_pct}{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_mute(args):
    """Mute speakers."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.mute()
        print(f"{Colors.GREEN}✓ Speakers muted{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_unmute(args):
    """Unmute speakers."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.unmute()
        print(f"{Colors.GREEN}✓ Speakers unmuted{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_play(args):
    """Play/pause."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.set_play_pause()
        print(f"{Colors.GREEN}✓ Play/pause toggled{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_next(args):
    """Next track."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.next_track()
        print(f"{Colors.GREEN}✓ Next track{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_prev(args):
    """Previous track."""
    speaker = get_speaker(args.host, args.port)
    try:
        await speaker.prev_track()
        print(f"{Colors.GREEN}✓ Previous track{Colors.NC}")
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


async def cmd_status(args):
    """Get speaker status."""
    speaker = get_speaker(args.host, args.port)
    try:
        print(f"KEF LSX Status (IP: {args.host}:{args.port})")
        print("=" * 40)
        
        # Get volume
        try:
            volume = await asyncio.wait_for(speaker.get_volume(), timeout=3.0)
            print(f"Volume: {round(volume * 100)}")
        except asyncio.TimeoutError:
            print(f"Volume: {Colors.YELLOW}Timeout{Colors.NC}")
        except Exception as e:
            print(f"Volume: {Colors.YELLOW}Error - {e}{Colors.NC}")
        
        # Get mute status
        try:
            muted = await asyncio.wait_for(speaker.is_muted(), timeout=3.0)
            print(f"Muted: {muted}")
        except asyncio.TimeoutError:
            print(f"Muted: {Colors.YELLOW}Timeout{Colors.NC}")
        except Exception as e:
            print(f"Muted: {Colors.YELLOW}Error - {e}{Colors.NC}")
        
        # Get source
        try:
            source = await asyncio.wait_for(speaker.get_source(), timeout=3.0)
            print(f"Source: {source}")
        except asyncio.TimeoutError:
            print(f"Source: {Colors.YELLOW}Timeout{Colors.NC}")
        except Exception as e:
            print(f"Source: {Colors.YELLOW}Error - {e}{Colors.NC}")
        
        # Get power status
        try:
            is_on = await asyncio.wait_for(speaker.is_on(), timeout=3.0)
            print(f"Power: {'On' if is_on else 'Off'}")
        except asyncio.TimeoutError:
            print(f"Power: {Colors.YELLOW}Timeout{Colors.NC}")
        except Exception as e:
            print(f"Power: {Colors.YELLOW}Error - {e}{Colors.NC}")
        
        # Get online status
        try:
            online = await asyncio.wait_for(speaker.is_online(), timeout=3.0)
            print(f"Online: {online}")
        except asyncio.TimeoutError:
            print(f"Online: {Colors.YELLOW}Timeout{Colors.NC}")
        except Exception as e:
            print(f"Online: {Colors.YELLOW}Error - {e}{Colors.NC}")
        
        print()
        
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='KEF LSX Control - Command line tool for KEF LSX first generation speakers',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s on
  %(prog)s source optical
  %(prog)s volume 50
  %(prog)s vol-up 10
  %(prog)s --host 192.168.1.50 status

Environment Variables:
  KEF_IP    Speaker IP address (overrides default)
        """
    )
    
    # Global options
    import os
    default_host = os.environ.get('KEF_IP', DEFAULT_HOST)
    
    parser.add_argument('--host', '-H', default=default_host,
                        help=f'Speaker IP address (default: {default_host})')
    parser.add_argument('--port', '-p', type=int, default=DEFAULT_PORT,
                        help=f'Speaker port (default: {DEFAULT_PORT})')
    
    # Subcommands
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')
    subparsers.required = True
    
    # On command
    parser_on = subparsers.add_parser('on', help='Turn speakers on')
    parser_on.set_defaults(func=cmd_on)
    
    # Off command
    parser_off = subparsers.add_parser('off', help='Turn speakers off (standby)')
    parser_off.set_defaults(func=cmd_off)
    
    # Source command
    parser_source = subparsers.add_parser('source', help='Change input source')
    parser_source.add_argument('source_name', nargs='?',
                               help='Source name: wifi, bluetooth, aux, optical, usb')
    parser_source.set_defaults(func=cmd_source)
    
    # Volume command
    parser_volume = subparsers.add_parser('volume', help='Set volume (0-100)')
    parser_volume.add_argument('level', type=int, nargs='?', help='Volume level (0-100)')
    parser_volume.set_defaults(func=cmd_volume)
    
    # Volume up command
    parser_vol_up = subparsers.add_parser('vol-up', help='Increase volume')
    parser_vol_up.add_argument('amount', type=int, nargs='?', default=5,
                               help='Amount to increase (default: 5)')
    parser_vol_up.set_defaults(func=cmd_vol_up)
    
    # Volume down command
    parser_vol_down = subparsers.add_parser('vol-down', help='Decrease volume')
    parser_vol_down.add_argument('amount', type=int, nargs='?', default=5,
                                 help='Amount to decrease (default: 5)')
    parser_vol_down.set_defaults(func=cmd_vol_down)
    
    # Mute command
    parser_mute = subparsers.add_parser('mute', help='Mute speakers')
    parser_mute.set_defaults(func=cmd_mute)
    
    # Unmute command
    parser_unmute = subparsers.add_parser('unmute', help='Unmute speakers')
    parser_unmute.set_defaults(func=cmd_unmute)
    
    # Play/pause command
    parser_play = subparsers.add_parser('play', help='Play/pause')
    parser_play.set_defaults(func=cmd_play)
    
    # Next track command
    parser_next = subparsers.add_parser('next', help='Next track')
    parser_next.set_defaults(func=cmd_next)
    
    # Previous track command
    parser_prev = subparsers.add_parser('prev', help='Previous track')
    parser_prev.set_defaults(func=cmd_prev)
    
    # Status command
    parser_status = subparsers.add_parser('status', help='Get speaker status')
    parser_status.set_defaults(func=cmd_status)
    
    # Parse arguments
    args = parser.parse_args()
    
    # Run the async function
    try:
        asyncio.run(args.func(args))
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Interrupted{Colors.NC}")
        sys.exit(130)
    except Exception as e:
        print(f"{Colors.RED}✗ Error: {e}{Colors.NC}")
        sys.exit(1)


if __name__ == '__main__':
    main()
