import os
import time
import logging
import configparser
from datetime import datetime


def load_config():
    """
    Load configuration from config.ini
    """

    config = configparser.ConfigParser()

    config_file = "config.ini"

    if not os.path.exists(config_file):
        raise FileNotFoundError(
            f"config.ini not found in {os.getcwd()}"
        )

    config.read(config_file)

    folder_path = config.get("SETTINGS", "folder_path")
    scan_interval = config.getint("SETTINGS", "scan_interval")
    log_file = config.get("SETTINGS", "log_file")

    print(f"Config Loaded Successfully")
    print(f"Folder Path : {folder_path}")
    print(f"Scan Interval : {scan_interval} seconds")
    print(f"Log File : {log_file}")

    return folder_path, scan_interval, log_file


def setup_logging(log_file):
    """
    Configure logging
    """

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(message)s"
    )


def get_existing_files(folder_path):
    """
    Get all existing files from folder
    """

    return set(
        f for f in os.listdir(folder_path)
        if os.path.isfile(os.path.join(folder_path, f))
    )


def monitor_folder(folder_path, scan_interval):
    """
    Monitor folder continuously
    """

    # Create folder automatically if missing
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Created folder: {folder_path}")

    print("\nFolder Monitoring Started...")
    print(f"Monitoring Folder: {folder_path}")
    print("Press CTRL+C to stop\n")

    logging.info(f"Monitoring started for: {folder_path}")

    known_files = get_existing_files(folder_path)

    while True:

        try:

            current_files = get_existing_files(folder_path)

            new_files = current_files - known_files

            if new_files:

                for file_name in new_files:

                    timestamp = datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    )

                    message = (
                        f"[{timestamp}] "
                        f"New file detected: {file_name}"
                    )

                    print(message)

                    logging.info(message)

            known_files = current_files

            time.sleep(scan_interval)

        except KeyboardInterrupt:

            print("\nMonitoring stopped by user.")
            break

        except Exception as error:

            print(f"Error: {error}")

            logging.error(
                f"Monitoring error: {error}"
            )

            time.sleep(scan_interval)


def main():

    try:

        folder_path, scan_interval, log_file = load_config()

        setup_logging(log_file)

        monitor_folder(
            folder_path,
            scan_interval
        )

    except Exception as error:

        print(
            f"Application Error: {error}"
        )


if __name__ == "__main__":
    main()