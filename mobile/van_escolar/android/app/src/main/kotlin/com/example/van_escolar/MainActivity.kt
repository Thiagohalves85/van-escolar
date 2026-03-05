package com.example.van_escolar

import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugins.firebase.messaging.FlutterFirebaseMessagingPlugin

class MainActivity: FlutterActivity() {
    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)
        
        // Registrar Firebase Messaging
        FlutterFirebaseMessagingPlugin.setFirebaseMessagingBackgroundExecutor(
            flutterEngine.dartExecutor.binaryMessenger
        )
    }
}
