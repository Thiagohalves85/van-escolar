/// Testes de widget para a tela de login.
///
/// Execute com: flutter test test/presentation/features/auth/login_screen_test.dart
library;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:van_escolar/application/providers/auth_provider.dart';
import 'package:van_escolar/application/providers/service_locator.dart';

import 'package:van_escolar/presentation/features/auth/login_screen.dart';

// ---------------------------------------------------------------------------
// FakeAuthNotifier — StateNotifier direto, sem herdar de AuthNotifier.
// Evita que _checkInitialAuth() seja chamado e sobrescreva o estado.
// ---------------------------------------------------------------------------
class FakeAuthNotifier extends StateNotifier<AuthState>
    implements AuthNotifier {
  FakeAuthNotifier({AuthState? initialState})
    : super(initialState ?? AuthState());

  @override
  Future<bool> login(String email, String password) async => true;

  @override
  Future<void> logout() async {}
}

// ---------------------------------------------------------------------------
// Helper: monta o widget com o FakeAuthNotifier injetado via Riverpod.
// ---------------------------------------------------------------------------
Widget buildSubject({FakeAuthNotifier? notifier}) {
  final fake = notifier ?? FakeAuthNotifier();
  return ProviderScope(
    overrides: [authNotifierProvider.overrideWith((_) => fake)],
    child: const MaterialApp(home: LoginScreen()),
  );
}

// ---------------------------------------------------------------------------
// Testes
// ---------------------------------------------------------------------------
void main() {
  group('LoginScreen — estrutura visual', () {
    testWidgets('exibe o título Login', (tester) async {
      await tester.pumpWidget(buildSubject());
      expect(find.text('Login'), findsOneWidget);
    });

    testWidgets('exibe dois campos de formulário (e-mail e senha)', (
      tester,
    ) async {
      await tester.pumpWidget(buildSubject());
      expect(find.byType(TextFormField), findsNWidgets(2));
    });

    testWidgets('exibe o label do campo E-mail', (tester) async {
      await tester.pumpWidget(buildSubject());
      expect(find.text('E-mail'), findsOneWidget);
    });

    testWidgets('exibe o label do campo Senha', (tester) async {
      await tester.pumpWidget(buildSubject());
      expect(find.text('Senha'), findsOneWidget);
    });

    testWidgets('exibe o botão Entrar', (tester) async {
      await tester.pumpWidget(buildSubject());
      expect(find.text('Entrar'), findsOneWidget);
    });

    testWidgets('exibe o link de cadastro', (tester) async {
      await tester.pumpWidget(buildSubject());
      expect(find.text('Ainda não tem conta? Cadastre-se'), findsOneWidget);
    });
  });

  group('LoginScreen — validações de formulário', () {
    testWidgets('mostra erro de e-mail vazio ao submeter', (tester) async {
      await tester.pumpWidget(buildSubject());

      await tester.tap(find.text('Entrar'));
      await tester.pump();

      expect(find.text('E-mail obrigatório'), findsOneWidget);
    });

    testWidgets('mostra erro de e-mail com formato inválido', (tester) async {
      await tester.pumpWidget(buildSubject());

      await tester.enterText(find.byType(TextFormField).first, 'nao-e-email');
      await tester.tap(find.text('Entrar'));
      await tester.pump();

      expect(find.text('Insira um e-mail válido'), findsOneWidget);
    });

    testWidgets('mostra erro de senha vazia ao submeter', (tester) async {
      await tester.pumpWidget(buildSubject());

      await tester.enterText(find.byType(TextFormField).first, 'ok@email.com');
      await tester.tap(find.text('Entrar'));
      await tester.pump();

      expect(find.text('Senha obrigatória'), findsOneWidget);
    });

    testWidgets('mostra erro de senha muito curta (<6 caracteres)', (
      tester,
    ) async {
      await tester.pumpWidget(buildSubject());

      await tester.enterText(find.byType(TextFormField).first, 'ok@email.com');
      await tester.enterText(find.byType(TextFormField).last, '12345');
      await tester.tap(find.text('Entrar'));
      await tester.pump();

      expect(find.text('Crie senha com 6+ caracteres'), findsOneWidget);
    });
  });

  group('LoginScreen — interações', () {
    testWidgets('alterna visibilidade da senha ao tocar no ícone', (
      tester,
    ) async {
      await tester.pumpWidget(buildSubject());

      // Senha oculta por padrão → ícone "olho aberto"
      expect(find.byIcon(Icons.visibility), findsOneWidget);

      await tester.tap(find.byIcon(Icons.visibility));
      await tester.pump();

      // Após toque → ícone "olho fechado"
      expect(find.byIcon(Icons.visibility_off), findsOneWidget);
    });

    testWidgets(
      'exibe CircularProgressIndicator e desabilita botão em estado de loading',
      (tester) async {
        final fake = FakeAuthNotifier(initialState: AuthState(isLoading: true));

        await tester.pumpWidget(buildSubject(notifier: fake));

        // Indicador de carregamento visível
        expect(find.byType(CircularProgressIndicator), findsOneWidget);

        // Botão sem handler (desabilitado)
        final button = tester.widget<ElevatedButton>(
          find.byType(ElevatedButton),
        );
        expect(button.onPressed, isNull);
      },
    );
  });
}
