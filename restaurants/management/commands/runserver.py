"""
Custom runserver command that prints the server URL when starting.
"""
from django.core.management.commands.runserver import Command as BaseRunserverCommand
import sys
import threading
import time


class Command(BaseRunserverCommand):
    help = 'Starts the development server and prints the running URL'
    
    def add_arguments(self, parser):
        """Add arguments to parser"""
        super().add_arguments(parser)
    
    def handle(self, *args, **options):
        """Override handle to parse and store address/port"""
        # Get address and port from options or command line
        if args:
            addrport = args[0]
        else:
            addrport = options.get('addrport', '')
            if not addrport and len(sys.argv) > 2:
                potential = sys.argv[2]
                if potential not in ['--help', '-h', '--version', '-v', '--noreload', '--nothreading'] and ':' not in potential:
                    # Check if it's just a port number
                    try:
                        int(potential)
                        addrport = potential
                    except ValueError:
                        addrport = ''
                elif ':' in potential:
                    addrport = potential
        
        # Parse address and port
        if not addrport:
            self.host = '127.0.0.1'
            self.port = '8000'
        elif ':' in addrport:
            self.host, self.port = addrport.split(':')
        else:
            self.host = '127.0.0.1'
            self.port = addrport
        
        # Print server info immediately
        self._print_server_info()
        
        # Call parent handle (this will call run, which calls inner_run)
        return super().handle(*args, **options)
    
    def _print_server_info(self):
        """Print server information"""
        try:
            import os
            # Clear screen for better visibility (optional)
            # os.system('cls' if os.name == 'nt' else 'clear')
            
            message = f"""
{'='*70}
🚀 RestaurantHub Server Starting...
{'='*70}
📍 Local URL:         http://{self.host}:{self.port}/
📍 Homepage:          http://{self.host}:{self.port}/
📍 Admin Login:       http://{self.host}:{self.port}/admin/
📍 Restaurant Owner:  http://{self.host}:{self.port}/restaurants/owner/dashboard/
"""
            if self.host != '0.0.0.0':
                message += f'📍 Network URL:       http://0.0.0.0:{self.port}/\n'
            message += '='*70 + '\n'
            
            # Write directly to stdout to ensure it appears
            sys.stdout.write(message)
            sys.stdout.flush()
        except Exception as e:
            # Fallback if anything fails
            print(f"\nRestaurantHub Server: http://{self.host}:{self.port}/\n")
            sys.stdout.flush()
    
    def inner_run(self, *args, **options):
        """Override inner_run to ensure message appears after Django's startup"""
        # Print message again after a short delay to ensure visibility
        def delayed_print():
            time.sleep(1.5)
            print('\n' + '─'*70)
            print('💡 Quick Links:')
            print(f'   Homepage:          http://{self.host}:{self.port}/')
            print(f'   Admin Login:       http://{self.host}:{self.port}/admin/')
            print(f'   Restaurant Owner:  http://{self.host}:{self.port}/restaurants/owner/dashboard/')
            print('─'*70 + '\n')
            sys.stdout.flush()
        
        thread = threading.Thread(target=delayed_print, daemon=True)
        thread.start()
        
        # Call parent inner_run
        super().inner_run(*args, **options)

