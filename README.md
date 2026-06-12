# Folder Monitoring Script

## Overview

This Python script monitors a specified directory and detects newly created files.

When a new file is detected:

- File name is captured
- Timestamp is recorded
- Information is written to a log file

## Requirements

Python 3.8+

## Configuration

Update config.ini

```ini
[SETTINGS]
folder_path = /path/to/watch
scan_interval = 10
log_file = monitor.log
```