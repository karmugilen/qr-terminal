import qrcode


FULL_BLOCK = "█"
UPPER_HALF = "▀"
LOWER_HALF = "▄"
EMPTY = " "


def make_qr_matrix(text: str, error_correction: int = qrcode.constants.ERROR_CORRECT_M) -> list[list[bool]]:
    qr = qrcode.QRCode(
        error_correction=error_correction,
        box_size=1,
        border=2,
    )
    qr.add_data(text)
    qr.make(fit=True)
    modules = qr.get_matrix()
    return modules


def render_matrix(matrix: list[list[bool]], invert: bool = True) -> str:
    rows = len(matrix)
    lines: list[str] = []

    for y in range(0, rows, 2):
        line: list[str] = []
        for x in range(len(matrix[0])):
            top = matrix[y][x]
            bottom = matrix[y + 1][x] if y + 1 < rows else False

            if invert:
                top, bottom = not top, not bottom

            if top and bottom:
                line.append(FULL_BLOCK)
            elif top:
                line.append(UPPER_HALF)
            elif bottom:
                line.append(LOWER_HALF)
            else:
                line.append(EMPTY)
        lines.append("".join(line))

    return "\n".join(lines)


def text_to_qr(text: str) -> str:
    matrix = make_qr_matrix(text)
    return render_matrix(matrix)
