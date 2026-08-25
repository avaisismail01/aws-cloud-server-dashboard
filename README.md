# AWS Cloud Server Dashboard

## Project Overview

An AWS-hosted Flask web dashboard for real-time monitoring of an Ubuntu EC2 server.

The dashboard displays important server metrics including CPU usage, memory usage, disk usage, uptime, hostname, and operating system information.

## Architecture

User Browser
     ↓
Nginx
     ↓
Flask Application
     ↓
Python + psutil
     ↓
AWS EC2 Ubuntu Server

## Technologies Used

- AWS EC2
- Ubuntu Linux
- Python
- Flask
- Jinja2
- HTML/CSS
- psutil
- Nginx
- Git
- GitHub

## Features

- Real-time CPU usage monitoring
- Memory usage monitoring
- Disk usage monitoring
- Server uptime
- Hostname information
- Operating system information
- Public web access through Nginx
- Flask application hosted on AWS EC2

## Project Structure

```text
aws-cloud-server-dashboard/
│
├── app.py
├── requirements.txt
├── .gitignore
└── templates/
    └── index.html
