import py_compile
import glob
import sys

def main():
    files = glob.glob('SpeakSmart/**/*.py', recursive=True)
    if not files:
        print('No Python files found under SpeakSmart/')
        return
    failed = []
    for f in files:
        try:
            py_compile.compile(f, doraise=True)
            print('OK:', f)
        except py_compile.PyCompileError as e:
            print('FAILED:', f)
            print(e)
            failed.append(f)
    if failed:
        print('\nSyntax check failed for', len(failed), 'files')
        sys.exit(2)
    print('\nAll files compiled successfully')

if __name__ == '__main__':
    main()
