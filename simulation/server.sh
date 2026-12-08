# Load the normal Bash configuration.
if [ -f ~/.bashrc ]; then
    source ~/.bashrc
fi

# Start the simulated server.
python3 -u /app/simulation/server.py