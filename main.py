import os, shutil

def main():
    """Copy the bundled entry image to the output directory."""
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.png')
    shutil.copyfile(src, os.path.join(out, 'entry.png'))
    print('wrote', os.path.join(out, 'entry.png'))

if __name__ == '__main__':
    main()
