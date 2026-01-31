"""Black formatter extension for nbdev export"""

__all__ = ['black_format']
__version__ = '0.0.1'

def black_format(cell):
    "Format code cells with black"
    if cell.cell_type != 'code': return
    try: import black
    except ImportError: raise ImportError("black not installed. Run: pip install black")
    try: cell.source = black.format_str(cell.source, mode=black.Mode()).strip()
    except black.InvalidInput: pass  # Leave malformed code unchanged
