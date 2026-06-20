import 'package:flutter/material.dart';

class RunWorldCupApp extends StatelessWidget {
  const RunWorldCupApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Run World Cup',
      theme: ThemeData(
        useMaterial3: true,
        colorSchemeSeed: const Color(0xFF1B873F),
        brightness: Brightness.dark,
      ),
      home: const HomePlaceholderScreen(),
    );
  }
}

class HomePlaceholderScreen extends StatelessWidget {
  const HomePlaceholderScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Text('🏆', style: TextStyle(fontSize: 64)),
            const SizedBox(height: 16),
            Text('RUN WORLD CUP', style: Theme.of(context).textTheme.headlineMedium),
            const SizedBox(height: 8),
            const Text('Every kilometer helps your country win.'),
          ],
        ),
      ),
    );
  }
}
