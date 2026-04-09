#!/bin/bash

# Take input
echo "Enter directory path:"
read dir

# Check if directory exists
if [ -d "$dir" ]; then
    echo "Files in directory:"
    ls "$dir"
else
    echo "Error: Directory does not exist"
fi
