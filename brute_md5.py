import hashlib
import time
from pwn import *
import signal
import sys
import pyfiglet
import argparse
from time import time
from termcolor import colored

def def_handler(sig, frame):
    print(f"")
    log.failure(colored(f"Ataque detenido por el usuario\n", 'red'))
    sys.exit(1)

signal.signal(signal.SIGINT, def_handler)

global result 

def figlet(text):
    a = pyfiglet.figlet_format(text)
    print(colored(f"{a}", 'green'))

def get_arguments():
    parser = argparse.ArgumentParser(description='Brute.MD5.# v1.0')
    parser._optionals.title = "Argumentos Opcionales"
    parser.add_argument("-o", "--output", dest="output", help="Guardar el resultado en un archivo de texto")

    required_arguments = parser.add_argument_group('Argumentos Requeridos')
    required_arguments.add_argument("-p", "--pass_hash", dest="pass_hash", help="MD5 Hash a Crackear.", required=True)
    required_arguments.add_argument("-w", "--wordlist", dest="wordlist", help="Wordlist para el ataque de fuerza bruta.", required=True)
    return parser.parse_args()


def crack_md5(wordlist, pass_hash):
    flag = 0
    attempts = 0

    try:
        pass_file = open(wordlist, 'r') 
    except Exception as e:
        print("[+] ¡No se ha encontrado el archivo especificado!")
        quit()

    p1 = log.progress(colored("Crackeando HASH", 'white'))
    p1.status(colored("Ataque iniciado tenga paciencia", 'white'))
    sleep(2)
    current_time = time()
    
    for word in pass_file:
        enc_wrd = word.encode('utf-8')
        digest = hashlib.md5(enc_wrd.strip()).hexdigest()    #One liner md5 encoder using hashlib.md5()
        
        attempts += 1   #To count total no. of attempts done by program.
        
        if digest == pass_hash:
            global result
            result = word     #Updating Result for save_result() function
            p1.success(colored(f"Hash PWND", 'green'))
            print(colored(f"\n[i]", 'green'), colored(f"Total de intentos de descifrar el hash MD5: {attempts}", 'white'))
            print(colored(f"[+]", 'green'), colored("Contraseña encontrada :", 'white'), colored(f" {word}", 'red'))
            flag = 1
            break     #Want to break "for loop" after finding correct answer.
        
    if flag == 0:
        p1.failure(colored(f"La contraseña no de encuentra en este diccionarion, inténtelo de nuevo con otro", 'yellow'))
        print(colored(f"\n[i]", 'green'), colored(f"Total de intentos de descifrar el hash MD5: {attempts}", 'white'))
        
def save_result(pass_hash, result, file_name):
    if result == "":
        failed_result = f"[*] MD5 Hash : {pass_hash}\n[!] Resultado: Contraseña no encontrada en la lista de palabras."     
        with open(file_name, 'w') as f:
            f.write(failed_result)

    else:
        cracked_result = f"[*] MD5 Hash : {pass_hash}\n[+] Contraseña Crackeada : " + result
        with open(file_name, 'w') as f:
            f.write(cracked_result)            

if __name__ == '__main__':
    #==================================================================================================================
    #For Fancy Styling 
    #==================================================================================================================
    figlet('Brute.MD5.#')   
    print(colored(f"Author: Pushpender  |  Website: https://technowlogy.tk", 'blue'))
    print(colored("Versión y Traducción: Kr4tos\n", 'blue'))    
    print("-"*70,"\n")
    #==================================================================================================================
    run_save_result_function = 0
    
    arguments = get_arguments()   #Taking Arguments from the Function
    #==================================================================================================================    
    if arguments.output == None:
        print(colored("[!]", 'red'), colored("¡Archivo de salida no definido, ¡el resultado no se guardará!", 'yellow'))
        print(colored("[!]", 'red'), colored("Para que sea guardado use el parámetro '-o'", 'yellow'))

    else:
        print(f"[*] Archivo de salida especificado, el resultado se guardará en \"{arguments.output}\"")
        run_save_result_function = 1
    
    crack_md5(arguments.wordlist, arguments.pass_hash)   #Calling Main Cracker Function
    #==================================================================================================================
    if run_save_result_function == 1:
        save_result(arguments.pass_hash, result, arguments.output)

    else:
        pass
        
    print("-"*70,)   
    
