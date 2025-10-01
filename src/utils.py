__author__ = "Priyanshu Raj"


"Output_Formatters"
ascii_colors = {'red':'\033[91m', 'green':'\033[92m', 'yellow':'\033[93m', 'blue':'\033[94m', 'magenta':'\033[95m', 'cyan':'\033[96m', 'white':'\033[97m', 'end':'\033[0m'}
c_text = lambda text, color: f"{ascii_colors[color]}{text}{ascii_colors['end']}"


def logo():
    va = """
█░█ █ █░█ █ █▀█   ▄▀█ █▀ ▀█▀ █░█ █▀▀ █ ▄▀█
▀▄▀ █ ▀▄▀ █ █▀▄   █▀█ ▄█ ░█░ █▄█ █▄▄ █ █▀█"""
    minerva = """
███╗░░░███╗██╗███╗░░██╗███████╗██████╗░██╗░░░██╗░█████╗░
████╗░████║██║████╗░██║██╔════╝██╔══██╗██║░░░██║██╔══██╗
██╔████╔██║██║██╔██╗██║█████╗░░██████╔╝╚██╗░██╔╝███████║
██║╚██╔╝██║██║██║╚████║██╔══╝░░██╔══██╗░╚████╔╝░██╔══██║
██║░╚═╝░██║██║██║░╚███║███████╗██║░░██║░░╚██╔╝░░██║░░██║
╚═╝░░░░░╚═╝╚═╝╚═╝░░╚══╝╚══════╝╚═╝░░╚═╝░░░╚═╝░░░╚═╝░░╚═╝"""
    print(c_text(va, 'blue'), end='\n\n')
    print(c_text(minerva, 'red'), end='\n\n\n')
    
def logger(level = 'info'):
    import logging
    import sys
    logging.basicConfig(
        format = '[%(asctime)s] %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('log.log', mode='a', encoding='utf-8')
        ]
    )
    def log(text, color='yellow'):
        print(c_text(text, color))
        logging.info(text)
    return log
