import 'package:dio/dio.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:van_escolar/core/errors/app_exception.dart';
import 'package:van_escolar/core/errors/error_handler.dart';

void main() {
  group('ErrorHandler.fromDioException', () {
    final fakeOpts = RequestOptions(path: '/test');

    DioException makeHttpError(int statusCode) {
      return DioException(
        requestOptions: fakeOpts,
        type: DioExceptionType.badResponse,
        response: Response(requestOptions: fakeOpts, statusCode: statusCode),
      );
    }

    test('status 401 → "Sessão expirada"', () {
      final ex = ErrorHandler.fromDioException(makeHttpError(401));
      expect(ex, isA<AppException>());
      expect(ex.statusCode, 401);
      expect(ex.message, contains('Sessão expirada'));
    });

    test('status 403 → mensagem de permissão', () {
      final ex = ErrorHandler.fromDioException(makeHttpError(403));
      expect(ex.statusCode, 403);
      expect(ex.message, contains('permissão'));
    });

    test('status 429 → mensagem de muitas tentativas', () {
      final ex = ErrorHandler.fromDioException(makeHttpError(429));
      expect(ex.statusCode, 429);
      expect(ex.message, contains('tentativas'));
    });

    test('status 500 → "Erro interno no servidor"', () {
      final ex = ErrorHandler.fromDioException(makeHttpError(500));
      expect(ex.message, contains('Erro interno'));
    });

    test('connectionTimeout → mensagem de timeout', () {
      final ex = ErrorHandler.fromDioException(
        DioException(
          requestOptions: fakeOpts,
          type: DioExceptionType.connectionTimeout,
        ),
      );
      expect(ex.statusCode, isNull);
      expect(ex.message, contains('Tempo limite'));
    });

    test('connectionError → mensagem de sem conexão', () {
      final ex = ErrorHandler.fromDioException(
        DioException(
          requestOptions: fakeOpts,
          type: DioExceptionType.connectionError,
        ),
      );
      expect(ex.message, contains('Sem conexão'));
    });

    test('400 com body JSON → usa mensagem do servidor', () {
      final ex = ErrorHandler.fromDioException(
        DioException(
          requestOptions: fakeOpts,
          type: DioExceptionType.badResponse,
          response: Response(
            requestOptions: fakeOpts,
            statusCode: 400,
            data: {'error': 'e-mail já está em uso'},
          ),
        ),
      );
      expect(ex.message, 'e-mail já está em uso');
    });
  });
}
