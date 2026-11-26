import subprocess

def main():
    while True:
        package = input("Введите имя пакета (или 'exit' для выхода): ").strip()
        if package.lower() == "exit":
            break
        if not package:
            print("⚠️ Имя пакета не может быть пустым.")
            continue

        command = [
            r"C:\Users\User\AppData\Local\Microsoft\WindowsApps\MicrosoftCorporationII.WindowsSubsystemForAndroid_8wekyb3d8bbwe\WsaClient.exe",
            "/launch",
            f"wsa://{package}"
        ]

        try:
            subprocess.run(command, check=True)
            print(f"✅ Приложение {package} запущено.")
        except subprocess.CalledProcessError as e:
            print(f"❌ Ошибка при запуске {package}: {e}")
        except FileNotFoundError:
            print("❌ Не найден WsaClient.exe. Проверьте путь.")

if __name__ == "__main__":
    main()
