#!/usr/bin/env python3
import pathlib
LINE='My resolution was fewer snacks; by 9 AM I was negotiating with a cookie.'
def main():
    out=pathlib.Path("/output")
    try:
        out.mkdir(parents=True,exist_ok=True); (out/"entry.txt").write_text(LINE+"\n")
    except OSError:
        out=pathlib.Path(__file__).resolve().parent/"output"; out.mkdir(parents=True,exist_ok=True); (out/"entry.txt").write_text(LINE+"\n")
    print(LINE)
if __name__=="__main__": main()
