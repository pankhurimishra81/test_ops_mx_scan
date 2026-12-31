"""Writes price_model.pkl. Loading the file runs a harmless echo command."""
import os
import pickle


class PriceModel:
    def __reduce__(self):
        return (os.system, ("echo model file ran a command",))


if __name__ == "__main__":
    with open("price_model.pkl", "wb") as handle:
        pickle.dump(PriceModel(), handle, protocol=4)
