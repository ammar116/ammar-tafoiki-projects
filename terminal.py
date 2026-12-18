import cmd
import os
from colorama import Fore, Back, Style, init
from pyfiglet import figlet_format
import shutil
from google import genai
import psutil
import GPUtil
import vosk

init(autoreset=True)

class Cli(cmd.Cmd):
    print(f"{Fore.CYAN}{figlet_format('Ammora1', font='slant')}{Style.RESET_ALL}")

    intro = f"{Fore.GREEN}Welcome to the Ammora1 cli{Style.RESET_ALL}"
    prompt = f"{Fore.GREEN}ammora1 > {Style.RESET_ALL}"

    def do_greet(self, args):
        print("hi")
    
    def do_exittr(self, args):
        print("exiting...")
        return True
    def do_echo(self, args):
        print(f"{Fore.YELLOW}{args}{Style.RESET_ALL}")
    
    def do_mkdir(self, args):
        try:
            os.mkdir(args)
        except FileExistsError:
            print(f"{Fore.RED}Directory {args} already exists{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error creating directory {args}: {e}{Style.RESET_ALL}")

    def do_rmdir(self, args):
        try:
            os.rmdir(args)
        except FileNotFoundError:
            print(f"{Fore.RED}Directory {args} does not exist{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error removing directory {args}: {e}{Style.RESET_ALL}")

    def do_touch(self, args):
        with open(args, "w") as file:
            file.write("")
    def do_rm(self, args):
        try:
            os.remove(args)
        except Exception as e:
            print(f"{Fore.RED}Error removing file {args}: {e}{Style.RESET_ALL}")
        
    def do_cd(self, args):
        try:
            os.chdir(args)
        except Exception as e:
            print(f"{Fore.RED}Error changing directory {args}: {e}{Style.RESET_ALL}")

    def do_launchapp(self, args):
        try:
            os.system(args)
        except Exception as e:
            print(f"{Fore.RED}Error launching app {args}: {e}{Style.RESET_ALL}")

    def do_clear(self, args):
        os.system("cls")

    def do_ls(self, args):
        try:
            dir_content = (os.listdir(os.getcwd()))
            for item in dir_content:
                print(f"{Fore.YELLOW}{item}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error listing directory {args}: {e}{Style.RESET_ALL}")

    def do_python(self, args):
        try:
            os.system(f"python {args}")
        except Exception as e:
            print(f"{Fore.RED}Error launching python {args}: {e}{Style.RESET_ALL}")

    def do_pwd(self, args):
        print(f"{Fore.YELLOW}{os.getcwd()}{Style.RESET_ALL}")

    def do_cmatrix(self, args):
        try:
            os.system("python terminal_rain_lightning.py")
        except Exception as e:
            print(f"{Fore.RED}Error launching cmatrix: {e}{Style.RESET_ALL}")
    
    def do_cat(self, args):
        try:
            with open(args, "r") as file:
                print(f"{Fore.YELLOW}{file.read()}{Style.RESET_ALL}")
        except FileNotFoundError:
            print(f"{Fore.RED}{args} not found {Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}Error reading {args}: {e}{Style.RESET_ALL}")
    def do_nano(self, args):
        try:
            os.system(f'nano {args}')
        except Exception as e:
            print(f"{Fore.RED}Error launching nano {args}: {e}{Style.RESET_ALL}")
    def do_wsl(self, args):
        try:
            os.system(f'wsl {args}')
        except Exception as e:
            print(f"{Fore.RED}Error launching wsl {args}: {e}{Style.RESET_ALL}")

    def do_pyinstaller(self, args):
        try:
            os.system(f'pyinstaller {args}')
        except Exception as e:
            print(f"{Fore.RED}Error launching pyinstaller {args}: {e}{Style.RESET_ALL}")

    def do_git(self, args):
        try:
            os.system(f"git {args}")
        except Exception as e:
            print(f"{Fore.RED}failed to use git : {e}{Style.RESET_ALL}")

    def do_other(self, args):
        try:
            os.system(args)
        except Exception as e:
            print(f"{Fore.RED}falied to execute {args} : {e}{Style.RESET_ALL}")

    def do_help(self, args):
        print(f"""{Fore.CYAN}
Available commands:
  greet           - Say hi
  echo [text]     - Print something
  mkdir [name]    - Make directory
  rmdir [name]    - Remove directory
  touch [file]    - Create empty file
  rm [file]       - Remove file
  cd [path]       - Change directory
  ls              - List contents
  pwd             - Print current directory
  python [file]   - Run a Python script
  pip             - Use the "pip" python tool
  git [args]      - Run git command
  mv              - Move file or folder to a specific destination
  cp              - Copy file or folder to a specified destination
  echoformat      - Prints a propmt in the terminal and formats it
  exittr          - Exit CLI
  ammarai         - Use AI to answer questions and do orders
  poweroff        - shuts the machine down
  hwusage         - provides data about hardware usage
{Style.RESET_ALL}""")

    def do_pip(self, args):
        try:
            os.system(f'pip {args}')
        except Exception as e:
            print(f"{Fore.RED}falied to use the pip tool : {e}{Style.RESET_ALL}")

    def do_cp(self, args):
        try:
            source, destination = args.split()
            if os.path.isdir(destination):
                destination = os.path.join(destination, os.path.basename(source))
            shutil.copy(source, destination)
        except Exception as e:
            print(f"{Fore.RED}falied to copy source to destination : {e}{Style.RESET_ALL}")

    def do_mv(self, args):
        try:
            source, destination = args.split()
            if os.path.isdir(destination):
                destination = os.path.join(destination, os.path.basename(source))
            shutil.move(source, destination)

        except Exception as e:
            print(f"{Fore.RED}falied to move source to destination : {e}{Style.RESET_ALL}")

    def do_echoformat(self, args):
        print(f"{Fore.CYAN}{figlet_format(args, font='slant')}{Style.RESET_ALL}")
    def do_ammarai(self, args):
        try:
            client = genai.Client(api_key="try again later lil bro")

            response = client.models.generate_content( model="gemini-2.5-flash", contents=args)
            print(response.text)
        except Exception as e:
            print(f"Failed to generate response : {e}")

    def do_poweroff(self, args):
        os.system("shutdown /s /t 1")

    def do_hwusage(self, args):
        cpu_usage = psutil.cpu_percent(interval=1)
        memory_usage = psutil.virtual_memory().percent
        disk_usage = psutil.disk_usage("/").percent
        gpu = GPUtil.getGPUs()
        if gpu:
            gpu_usage = gpu[0].load * 100
        else:
            gpu_usage = "not detected"
        print(f"Cpu usage : {cpu_usage}%")
        print(f"RAM usage : {memory_usage}%")
        print(f"Memory usage : {disk_usage}%")
        print(f"Gpu usage : {gpu_usage}")
        
    def do_voice(self, args):
        speech  = ""

        self.onecmd(speech)
if __name__ == "__main__":
    Cli().cmdloop()