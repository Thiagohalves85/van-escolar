# Environment Configuration for Van Escolar Mobile

## API Base URL Configuration

The Flutter app supports different API URLs based on the build environment.

### Development (Android Emulator)
```bash
flutter run --dart-define=API_BASE_URL=http://10.0.2.2:8080
```

### Development (iOS Simulator)
```bash
flutter run --dart-define=API_BASE_URL=http://localhost:8080
```

### Development (Physical Device - Local Network)
1. Find your computer's local IP address
   - Windows: `ipconfig` (look for IPv4 Address)
   - macOS/Linux: `ifconfig` or `ip addr`
   
2. Run with your IP:
```bash
flutter run --dart-define=API_BASE_URL=http://192.168.1.XXX:8080
```

### Production (OCI Server)
```bash
flutter run --dart-define=API_BASE_URL=http://YOUR_OCI_IP:8080
```

Or for a release build:
```bash
flutter build apk --dart-define=API_BASE_URL=http://YOUR_OCI_IP:8080
```

### Production (With Domain and HTTPS)
```bash
flutter build apk --dart-define=API_BASE_URL=https://api.yourdomain.com
```

## Building for Production

### APK for Android
```bash
flutter build apk --release --dart-define=API_BASE_URL=https://api.vanescolar.com.br
```

### AAB for Google Play
```bash
flutter build appbundle --release --dart-define=API_BASE_URL=https://api.vanescolar.com.br
```

### iOS
```bash
flutter build ios --dart-define=API_BASE_URL=https://api.vanescolar.com.br
```

## Quick Start for Physical Device

1. **Start the API on your computer:**
   ```bash
   cd C:\Users\Usuario\Documents\projetos\go\van-escolar
   go run ./cmd/van-escolar/main.go
   ```

2. **Find your IP address:**
   ```bash
   ipconfig
   # Look for "IPv4 Address" under your active network adapter
   ```

3. **Run Flutter on your device:**
   ```bash
   flutter devices  # List connected devices
   flutter run --dart-define=API_BASE_URL=http://YOUR_IP:8080
   ```

4. **Make sure your phone and computer are on the same WiFi network**
