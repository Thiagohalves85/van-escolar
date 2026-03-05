/// Testes de widget para LoadingOverlay.
///
/// Execute com: flutter test test/core/widgets/loading_overlay_test.dart
library;

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:van_escolar/core/widgets/loading_overlay.dart';

void main() {
  group('LoadingOverlay Widget Tests', () {
    testWidgets('shows loading indicator when isLoading is true', (
      WidgetTester tester,
    ) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: LoadingOverlay(isLoading: true, child: Text('Content')),
        ),
      );

      // Verify loading indicator is shown
      expect(find.byType(CircularProgressIndicator), findsOneWidget);

      // Verify content is still in tree but blocked
      expect(find.text('Content'), findsOneWidget);
    });

    testWidgets('hides loading indicator when isLoading is false', (
      WidgetTester tester,
    ) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: LoadingOverlay(isLoading: false, child: Text('Content')),
        ),
      );

      // Verify loading indicator is not shown
      expect(find.byType(CircularProgressIndicator), findsNothing);

      // Verify content is shown
      expect(find.text('Content'), findsOneWidget);
    });

    testWidgets('blocks user interaction when loading', (
      WidgetTester tester,
    ) async {
      bool buttonPressed = false;

      await tester.pumpWidget(
        MaterialApp(
          home: LoadingOverlay(
            isLoading: true,
            child: ElevatedButton(
              onPressed: () => buttonPressed = true,
              child: const Text('Press me'),
            ),
          ),
        ),
      );

      // Try to tap button
      await tester.tap(find.text('Press me'));
      await tester.pump();

      // Button should not have been pressed
      expect(buttonPressed, false);
    });

    testWidgets('allows user interaction when not loading', (
      WidgetTester tester,
    ) async {
      bool buttonPressed = false;

      await tester.pumpWidget(
        MaterialApp(
          home: LoadingOverlay(
            isLoading: false,
            child: ElevatedButton(
              onPressed: () => buttonPressed = true,
              child: const Text('Press me'),
            ),
          ),
        ),
      );

      // Tap button
      await tester.tap(find.text('Press me'));
      await tester.pump();

      // Button should have been pressed
      expect(buttonPressed, true);
    });
  });
}
