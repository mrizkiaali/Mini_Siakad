from services.siakad import SIAKAD

try:
    SIAKAD().jalankan()
except (KeyboardInterrupt, EOFError):
    print("\nProgram ditutup.")
