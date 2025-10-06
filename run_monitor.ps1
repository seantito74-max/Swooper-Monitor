# -----------------------------
# run_monitor.ps1
# -----------------------------
# Activate the virtual environment
Write-Host "Activating virtual environment..."
& "C:\Users\Sean Tito\swoopa_monitor\venv\Scripts\Activate.ps1"

# Check if activation succeeded
if ($?) {
    Write-Host "Virtual environment activated."
} else {
    Write-Host "Failed to activate virtual environment. Exiting..."
    exit
}

# Run the Python monitor script
Write-Host "Starting Python monitor..."
python "C:\Users\Sean Tito\swoopa_monitor\run_monitor.py"

# Optional: keep the terminal open
Write-Host "Monitor stopped. Press any key to exit..."
$host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")



