from qr_terminal.core import make_qr_matrix, render_matrix, text_to_qr


def test_make_qr_matrix_returns_square_bool_grid():
    matrix = make_qr_matrix("hello")
    assert len(matrix) > 0
    assert all(isinstance(row, list) for row in matrix)
    assert all(isinstance(cell, (bool, int)) for row in matrix for cell in row)
    assert all(len(row) == len(matrix[0]) for row in matrix)


def test_render_matrix_produces_string():
    matrix = make_qr_matrix("test")
    rendered = render_matrix(matrix)
    assert isinstance(rendered, str)
    assert len(rendered) > 0
    assert "\n" in rendered


def test_text_to_qr_end_to_end():
    result = text_to_qr("https://example.com")
    assert isinstance(result, str)
    lines = result.split("\n")
    assert len(lines) > 5


def test_different_inputs_produce_different_qr():
    qr1 = text_to_qr("hello")
    qr2 = text_to_qr("world")
    assert qr1 != qr2


def test_render_uses_unicode_blocks():
    result = text_to_qr("abc")
    valid_chars = set("█▀▄ \n")
    assert all(c in valid_chars for c in result)
