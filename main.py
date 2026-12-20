import minecraft_launcher_lib
import os
import subprocess


user_windows = os.environ ['USERNAME']
minecraft_directory = f"C://Users//{user_windows}//AppData//Roaming//xlauncher"


# Instalación de minecraft
def install_minecraft():
    minecraft_version = input('Instalar Versión: ')
    minecraft_launcher_lib.install.install_minecraft_version(minecraft_version, minecraft_directory)

# Instalar forge
def install_forge():
    forge_ver = input('Dime la versión: ')
    forge = minecraft_launcher_lib.forge.find_forge_version(forge_ver)
    print('forge')
    minecraft_launcher_lib.forge.find_forge_version(
    forge, minecraft_directory)
    print('Instalado Forge')

# Ver todas las versiones que tengo instaladas
def ejecuta_mine(mine_user):
    forts = minecraft_launcher_lib.utils.get_installed_versions(minecraft_directory)
    for fort in forts:
        print(fort['id'])
    mine_user = input('Nombre: ')
    version = input('Versión: ')

    options = {
    'username': mine_user,
    'uuid': '',
    'token': '',

    "jvmArguments": [], #The jvArguments
    "launcherVersion": "beta 1.0",
}



# Ejecutar Minecraft
    minecraft_command = minecraft_launcher_lib.command.get_minecraft_command(
        version, minecraft_directory, options)

    subprocess.run(minecraft_command)



def menu():
    mine_user = input('Nombre: ')
    print(f'Bienvenido al launcher personal {mine_user}\n\n')
    print('Instalar Minecraft (0). \nInstalar Forge (1). \nEjecutar Minecraft (2)' )
    formulario = input('Dime que deseas hacer: ')
    if formulario == "0":
        install_minecraft()
    if formulario == "1":
        install_forge
    if formulario == "2":
        ejecuta_mine('mine_user')


if __name__ == '__main__':
    menu()