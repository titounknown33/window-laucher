# Window Launcher - Remote System Control

A Flask-based web application that provides remote control capabilities for Windows systems, including application launching, system monitoring, and process management.

## 🚀 Features

- **Remote Application Launching**: Launch applications like Chrome, OnceHuman, and Delta Force games
- **System Control**: Shutdown, reboot, and lock your PC remotely
- **Real-time System Monitoring**: 
  - CPU usage, frequency, and temperature
  - RAM usage and availability
  - GPU information and statistics
- **Process Management**: View and terminate running applications
- **Modern Web Interface**: Responsive design optimized for mobile and desktop
- **Live Stats Updates**: Real-time system statistics with auto-refresh

## 📋 Requirements

- Python 3.7+
- Windows OS
- Administrator privileges (for some system operations)

## 🛠️ Installation

1. **Clone the repository**
   ```powershell
   git clone https://github.com/titounknown33/window-laucher.git
   cd window-laucher
   ```

2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```powershell
   python launcher.py
   ```

   Or use the batch file:
   ```powershell
   start_launcher.bat
   ```

4. **Access the web interface**
   - Open your browser and navigate to `http://localhost:5000`
   - Or access remotely using your machine's IP address

## 📦 Dependencies

- **Flask**: Web framework
- **psutil**: System and process utilities
- **py-cpuinfo**: CPU information retrieval
- **GPUtil**: GPU monitoring
- **wmi**: Windows Management Instrumentation
- **pywin32**: Windows API access

## 🎮 Supported Applications

- **Google Chrome**: Launch and close browser instances
- **OnceHuman**: Launch via Steam (Game ID: 2139460)
- **Delta Force**: Launch via Steam (Game ID: 2507950)

## 📱 Web Interface

The application features a modern, responsive web interface with:

- **App Cards**: Visual application launcher with icons
- **System Stats Panel**: Real-time hardware monitoring
- **Running Apps List**: View and manage active processes
- **Control Panel**: System power management (shutdown, reboot, lock)

## 🔧 Configuration

### Adding New Applications

To add new applications, modify the `launcher.py` file:

1. Add a new route for launching the application
2. Add the corresponding HTML in the template
3. Include an icon in the `static/` directory

### Customizing System Monitoring

The `/stats` endpoint provides JSON data for:
- CPU usage and frequency
- RAM usage statistics
- GPU information (if available)
- System temperatures (when supported)

## 🗂️ Project Structure

```
Test Project/
├── launcher.py                 # Main Flask application
├── requirements.txt           # Python dependencies
├── start_launcher.bat        # Windows batch starter
├── run_waitress.py          # Waitress server configuration
├── run_waitress_silent.vbs  # Silent VBS launcher
├── static/                  # Static assets
│   ├── chrome.png
│   ├── deltaforce.png
│   └── oncehuman.png
├── waitress-web-app/        # Alternative web app structure
└── window-launcher/         # Duplicate project structure
```

## 🚀 Deployment Options

### Local Development
```powershell
python launcher.py
```

### Production with Waitress
```powershell
python run_waitress.py
```

### Silent Background Service
```powershell
run_waitress_silent.vbs
```

## 🔒 Security Considerations

- **Network Access**: Be cautious when exposing the application over a network
- **Administrator Rights**: Some system operations require elevated privileges
- **Authentication**: Consider adding authentication for production use
- **Firewall**: Configure Windows Firewall appropriately

## 🐛 Troubleshooting

### Common Issues

1. **Permission Denied**: Run as Administrator for system operations
2. **Port Already in Use**: Change the port in `launcher.py` or kill existing processes
3. **Module Not Found**: Ensure all dependencies are installed via `pip install -r requirements.txt`
4. **GPU Stats Not Available**: GPUtil may not detect all GPU types

### Debug Mode

Enable debug mode by uncommenting the last lines in `launcher.py`:
```python
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📞 Support

For support and questions, please open an issue on the GitHub repository.

---

**⚠️ Disclaimer**: This application provides system-level control over your Windows machine. Use responsibly and ensure proper security measures when deploying over a network.