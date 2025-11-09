from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
def main():
    working_dir = "Calculator"
    #print(write_file(working_dir, "lorem.txt", "this isn't lorem ipsum"))
    #print(write_file(working_dir, "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    #print(write_file(working_dir, "/tmp/temp.txt", "this should not be allowed"))
    print(run_python_file(working_dir, "main.py"))
    print(run_python_file(working_dir, "test.py"))
    print(run_python_file(working_dir, "..//main/.py"))
main()

