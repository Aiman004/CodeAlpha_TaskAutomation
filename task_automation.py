"""Task Automation - CodeAlpha Python Task 3, by Aiman Naveed.
My real problem: photos and notes mixed in one folder. This sorts .jpg
files into images/ and pulls email addresses out of a .txt file.
Run: python task_automation.py --demo
"""
import os, re, shutil, sys
def move_jpgs(folder):
    dest=os.path.join(folder,"images"); os.makedirs(dest,exist_ok=True); moved=0
    for name in os.listdir(folder):
        if name.lower().endswith(".jpg"):
            shutil.move(os.path.join(folder,name), os.path.join(dest,name)); moved+=1
            print(f"Moved {name} -> images/")
    print(f"Done, {moved} photo(s) sorted."); return moved
def extract_emails(txt_path, out_path="emails.txt"):
    text=open(txt_path,encoding="utf-8",errors="ignore").read()
    emails=sorted(set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)))
    open(out_path,"w").write("\n".join(emails)+"\n")
    print(f"Found {len(emails)} email(s), saved to {out_path}"); return emails
if __name__=="__main__":
    if "--demo" in sys.argv:
        os.makedirs("demo_folder",exist_ok=True)
        for n in ["pic1.jpg","pic2.jpg","notes.txt"]:
            open(os.path.join("demo_folder",n),"w").write("Contact ali@example.com or sara@test.pk, again ali@example.com")
        move_jpgs("demo_folder"); extract_emails("demo_folder/notes.txt","demo_folder/emails.txt")
    else:
        folder=input("Folder path: ").strip() or "."
        move_jpgs(folder)
