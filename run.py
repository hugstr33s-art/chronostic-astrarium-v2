"""Run one standalone edition from its folder or locally built application."""
import hashlib, io, os, platform, subprocess, sys, tempfile, zipfile
from pathlib import Path

APP = 'Astrarium-2.3'
DIGEST = {'windows': '0a0487b096e673721e27b7abaa8de0b416b5497c2b17ada2e714d57842cebe4c', 'linux': '5c5673fc7fc7c9927bff4640092fe484532ed859bff213444de5adebcb76f294'}
def target():
    win = sys.platform == 'win32' and sys.version_info[:2] == (3,12)
    linux = sys.platform == 'linux' and sys.version_info[:2] == (3,11)
    if (not (win or linux) or sys.implementation.name != 'cpython' or
            platform.machine().lower() not in ('amd64','x86_64') or sys.maxsize<=2**32):
        raise SystemExit('Use 64-bit CPython 3.12 on Windows or CPython 3.11 on x86-64 Linux.')
    return 'windows' if win else 'linux'

def read_bundle():
    name='runtime/'+target()+'.bin'
    if __name__=='__main__' and getattr(globals().get('__loader__'),'archive',None):
        with zipfile.ZipFile(__loader__.archive) as z:
            data=z.read(name)
    else:
        data=(Path(__file__).resolve().parent/name).read_bytes()
    if hashlib.sha256(data).hexdigest()!=DIGEST[target()]:
        raise SystemExit('The runtime does not match this edition. Extract a fresh copy.')
    return name,data

def main():
    name,data=read_bundle()
    if sys.argv[1:]==['verify']:
        print(APP,'runtime SHA-256 verified',DIGEST[target()])
        return 0
    env=os.environ.copy()
    env.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1',
               PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1')
    env.pop('PYTHONPATH',None)
    env.pop('PYTHONHOME',None)
    with tempfile.TemporaryDirectory(prefix='instrument-') as dest:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            z.extractall(dest)
        return subprocess.run([sys.executable,'-s','-B','-X','utf8',str(Path(dest)/'entry.pyc'),*sys.argv[1:]],env=env).returncode

if __name__=='__main__':
    raise SystemExit(main())
