# Load the normal Bash configuration.
if [ -f ~/.bashrc ]; then
    source ~/.bashrc
fi

# Start the automated client.
python3 -u /app/simulation/client.py