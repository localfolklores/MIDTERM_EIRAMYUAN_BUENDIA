#!/bin/bash

mkdir -p MIDTERM/PythonScripts
mkdir -p MIDTERM/PostmanCollection
mkdir -p MIDTERM/Documentation
mkdir -p MIDTERM/Screenshots
mkdir -p MIDTERM/Recordings
mkdir -p MIDTERM/Backup

touch MIDTERM/Documentation/student_info.txt
touch MIDTERM/Documentation/log.txt

echo "Complete name: YOUR NAME"&gt;MIDTERM/Documentation/student_info.txt
echo "Course and Section: YOUR SECTION"&gt;&gt;MIDTERM/Documentation/student_info.txt
echo "Date Executed: $(date)"&gt;&gt;MIDTERM/Documentation/student_info.txt

echo "Current Date and Time:"
date

echo "Current User:"
whoami

echo "Current Working Directory:"
pwd

echo "IP Address"
hostname -I

cp MIDTERM/Documentation/* MIDTERM/Backup/

tar -czvf backup.tar.gz MIDTERM/Backup

echo "Recursive List:"
ls -R MIDTERM
