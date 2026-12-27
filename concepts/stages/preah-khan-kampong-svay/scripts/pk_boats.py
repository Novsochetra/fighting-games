"""The bull with his deck and his wet legs, the ox-cart whole and broken, and the previews of the rides in ../sheets/, in one go. The
jet out of his trunk is PixelLab's (`pk_pixellab_spray.py`), the raft and its posts are the moat's (`pk_moat_painted_raft.py`,
`pk_moat_painted_posts.py`): the previews show them, so run this after `pk_moat_painted.py`.

    ~/flux3-env/bin/python pk_boats.py
"""
import pk_boats_bull
import pk_boats_bull_drink
import pk_boats_cart
import pk_boats_preview
import pk_boats_wet
import pk_boats_wreck

if __name__ == '__main__':
    for part in (pk_boats_bull, pk_boats_wet, pk_boats_bull_drink, pk_boats_cart, pk_boats_wreck, pk_boats_preview):
        part.main()
