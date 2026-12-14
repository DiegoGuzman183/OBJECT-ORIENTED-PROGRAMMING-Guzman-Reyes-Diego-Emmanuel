
import unittest
from unittest.mock import Mock, patch
import mysql.connector
from models.user_model import UserModel
from models.connection_db import Conexion
from controllers.auth_controller import Authentication


class AuthenticationTests(unittest.TestCase):
    def setUp(self):
        self.model = UserModel()
        self.connection = Mock()
        self.cursor = self.connection.cursor.return_value
        self.model.conexion_db = Mock()
        self.model.conexion_db.conectar.return_value = self.connection

    def test_registration_hashes_password_and_commits(self):
        self.assertEqual(self.model.registrar_usuario('Diego', 'f@example.com', 'secret'), 'ok')
        query, params = self.cursor.execute.call_args.args
        self.assertIn('username', query)
        self.assertNotEqual(params[2], 'secret')
        self.assertTrue(self.model.verificar_password('secret', params[2]))
        self.connection.commit.assert_called_once()
        self.cursor.close.assert_called_once()
        self.connection.close.assert_called_once()

    def test_duplicate_registration(self):
        self.cursor.execute.side_effect = mysql.connector.IntegrityError()
        self.assertEqual(self.model.registrar_usuario('Diego', 'f@example.com', 'secret'), 'duplicado')
        self.connection.commit.assert_not_called()
        self.connection.close.assert_called_once()

    def test_login_and_incorrect_password(self):
        self.cursor.fetchone.return_value = (1, 'Diego', self.model.hash_password('secret'))
        self.assertEqual(self.model.validar_usuario('f@example.com', 'secret'), (1, 'Diego'))
        self.assertIsNone(self.model.validar_usuario('f@example.com', 'wrong'))
        self.cursor.execute.assert_called_with(unittest.mock.ANY, ('f@example.com',))

    def test_database_unavailable(self):
        self.model.conexion_db.conectar.return_value = None
        self.assertEqual(self.model.registrar_usuario('F', 'f@example.com', 'secret'), 'error')
        self.assertIsNone(self.model.validar_usuario('f@example.com', 'secret'))

    def test_connection_configuration(self):
        with patch('models.connection_db.mysql.connector.connect', return_value=self.connection) as connect:
            db = Conexion()
            self.assertIs(db.conectar(), self.connection)
            self.assertEqual(connect.call_args.kwargs['database'], db.base_datos)
            self.assertTrue(db.probar())
            self.connection.close.assert_called_once()

    def test_controller_rejects_invalid_registration(self):
        view = Mock()
        controller = Authentication(self.model, view)
        controller.vista_registro = Mock()
        for data in [('', '', '', ''), ('F', 'invalid', 's', 's'), ('F', 'f@example.com', 'a', 'b')]:
            controller.vista_registro.obtener_datos.return_value = data
            controller.registrar_usuario()
        self.model.conexion_db.conectar.assert_not_called()
        self.assertEqual(controller.vista_registro.mostrar_mensaje.call_count, 3)


if __name__ == '__main__':
    unittest.main()
