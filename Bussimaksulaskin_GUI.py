"""
 Ohjelmointi 1
 Taso: Alkeellinen

 GUI-projekti: Bussimaksulaskuri
 Ohjelman avulla käyttäjä voi laskea bussilippujen kokonaishinnan euroina, kun
 hän on ensiksi syöttänyt kunkin matkustajatyypin lukumäärän.
 Matkustajatyyppejä on viisi erilaista:
 lapsi (alle 13v; hinta 1,20e)
 nuori (13-17v; hinta 1,90e)
 opiskelija (hinta 2,10e)
 aikuinen (yli 18v; hinta 3,20e)
 eläkeläinen (hinta 1,80e)

"""

from tkinter import *


class Bussimaksulaskin:

    def __init__(self):

        self.__gui = Tk()
        self.__gui.title("Bussimaksulaskin")

        # Käyttöliittymässä näkyvät tekstit.
        self.__ohjeistus = Label(self.__gui,
                                 text="Syötä matkustajien lukumäärät:")
        self.__lapset = Label(self.__gui, text="Lapset (alle 13v):")
        self.__nuoret = Label(self.__gui, text="Nuoret (13-17v):")
        self.__opiskelijat = Label(self.__gui, text="Opiskelijat:")
        self.__aikuiset = Label(self.__gui, text="Aikuiset (yli 18v):")
        self.__elakelaiset = Label(self.__gui, text="Eläkeläiset:")

        self.__hinta = Label(self.__gui, text="")
        self.__virheilmoitus = Label(self.__gui, text="")

        # Käyttöliittymän syötekentät.
        self.__lapset_lkm = Entry()
        self.__nuoret_lkm = Entry()
        self.__opiskelijat_lkm = Entry()
        self.__aikuiset_lkm = Entry()
        self.__elakelaiset_lkm = Entry()

        # Käyttöliittymän painikkeet.
        self.__laske = Button(self.__gui, text="Laske hinta",
                              background="lightgreen",
                              command=self.tarkista_syote)
        self.__lopeta = Button(self.__gui, text="Lopeta", background="red",
                               command=self.lopeta)

        # Elementtien asettelu käyttöliittymässä.
        self.__ohjeistus.grid(row=0, column=0)

        self.__lapset.grid(row=1, column=0, sticky=W)
        self.__nuoret.grid(row=2, column=0, sticky=W)
        self.__opiskelijat.grid(row=3, column=0, sticky=W)
        self.__aikuiset.grid(row=4, column=0, sticky=W)
        self.__elakelaiset.grid(row=5, column=0, sticky=W)

        self.__lapset_lkm.grid(row=1, column=1)
        self.__nuoret_lkm.grid(row=2, column=1)
        self.__opiskelijat_lkm.grid(row=3, column=1)
        self.__aikuiset_lkm.grid(row=4, column=1)
        self.__elakelaiset_lkm.grid(row=5, column=1)

        self.__laske.grid(row=6, column=5, sticky=E)
        self.__lopeta.grid(row=7, column=5, sticky=E)

        self.__hinta.grid(row=6, column=0)
        self.__virheilmoitus.grid(row=7, column=0)

        self.__gui.mainloop()

    def tarkista_syote(self):
        """
        Tarkistaa, ovatko syötetyt arvot positiivisia kokonaislukuja.
        Virheestä ilmoitetaan käyttäjälle. Tyhjät kenttä tulkitaan nolliksi.
        Syötteiden ollessa ok, jatkaa laskemaan lippujen kokonaishinnan.
        """

        # Hinta per matkustajan status.
        lapsi = 1.20
        nuori = 1.90
        opiskelija = 2.10
        aikuinen = 3.20
        elakelainen = 1.80

        status_hinnat = [lapsi, nuori, opiskelija, aikuinen, elakelainen]

        matkustajat = [self.__lapset_lkm, self.__nuoret_lkm,
                       self.__opiskelijat_lkm, self.__aikuiset_lkm,
                       self.__elakelaiset_lkm]
        hinnat = []

        # Käy kunkin matkustajatyypin määrän läpi ja laskee sen hinnan.
        for i in range(len(matkustajat)):

            # Tarkistaa, onko arvoa syötetty, jos ei, se tulkitaan nollaksi.
            if len(matkustajat[i].get()) > 0:

                # Tarkistaa, onko syöte positiivinen kokonaisluku.
                try:
                    hinta = status_hinnat[i] * int(matkustajat[i].get())
                    if hinta < 0:
                        self.tulosta_virheilmoitus()
                        self.nollaa_hinta()
                        return

                except ValueError:
                    self.tulosta_virheilmoitus()
                    self.nollaa_hinta()
                    return

            else:
                hinta = 0

            hinnat.append(hinta)

        # Kunkin hinnan ollessa selvä, jatketaan laskemaan kokonaishinta.
        h_lapsi, h_nuori, h_opiskelija, h_aikuinen, h_elakelainen = hinnat
        self.laske_kokonaishinta(h_lapsi, h_nuori, h_opiskelija, h_aikuinen,
                                 h_elakelainen)

    def laske_kokonaishinta(self, h_lapsi, h_nuori, h_opiskelija, h_aikuinen,
                            h_elakelainen):
        """
        Laskee lippujen kokonaishinnan ja näyttää sen käyttöliittymässä.
        :param h_lapsi: lasten lippujen kokonaishinta.
        :param h_nuori: nuorten lippujen kokonaishinta.
        :param h_opiskelija: opiskelijoiden lippujen kokonaishinta.
        :param h_aikuinen: aikuisten lippujen kokonaishinta.
        :param h_elakelainen: eläkeläisten lippujen kokonaishinta.
        """

        hinta = h_lapsi + h_nuori + h_opiskelija + h_aikuinen + h_elakelainen
        self.nollaa_virheilmoitus()
        self.__hinta.configure(text=f"Matkan kokonaishinta: {hinta:.2f} e")

    def nollaa_hinta(self):
        """
        Nollaa käyttöliittymässä näkyvän lasketun hinnan.
        """
        self.__hinta.configure(text="")

    def nollaa_virheilmoitus(self):
        """
        Nollaa käyttöliittymässä näkyvän mahdollisen virheilmoituksen.
        """
        self.__virheilmoitus.configure(text="")

    def tulosta_virheilmoitus(self):
        """
        Tulostaa virheilmoituksen.
        """
        self.__virheilmoitus.configure(text="Syötteiden tulee olla"
                                            " positiivisia"
                                            " kokonaislukuja!")

    def lopeta(self):
        """
        Lopettaa ohjelman suorittamisen.
        """
        self.__gui.destroy()


def main():
    Bussimaksulaskin()


if __name__ == "__main__":
    main()
