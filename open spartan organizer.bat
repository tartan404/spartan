@echo off
title Spartan Organizer
cd /d "%~dp0"
py "spartan organizer.py"
if errorlevel 1 python "spartan organizer.py"
pause