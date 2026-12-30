#!/usr/bin/env python3
"""Lightweight CLI tool for quick system health diagnostics."""

import os
import platform
import shutil


def check_disk(path="/"):
    total, used, free = shutil.disk_usage(path)
    gb = 1024 ** 3
    percent = (used / total) * 100
    return f"{used / gb:.1f} GB / {total / gb:.1f} GB ({percent:.1f}% used)"


def check_load():
    if hasattr(os, "getloadavg"):
        load1, load5, load15 = os.getloadavg()
        return f"{load1:.2f}, {load5:.2f}, {load15:.2f}"
    return "N/A on this OS"


def main():
    print("=== System Health Check ===")
    print(f"OS:           {platform.system()} {platform.release()}")
    print(f"Architecture: {platform.machine()}")
    print(f"CPU Cores:    {os.cpu_count()}")
    print(f"Load Avg:     {check_load()}")
    print(f"Disk Usage:   {check_disk()}")


if __name__ == "__main__":
    main()
