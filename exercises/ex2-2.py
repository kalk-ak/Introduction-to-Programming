def rem_first(fname):
    with open(fname) as file_in:
        with open("rem_" + fname, "w") as file_out:
            for line in file_in:
                file_out.write(line[1:])


with open("pokemon.txt", "w") as experiment:
    experiment.write(
        """I want to be the very best,\nLike no one ever was.\nTo catch them is my real test,\nTo train them is my cause!"""
    )

fp = open("rem_pokemon.txt", "r")
data = fp.readlines()
fp.close()
fp2 = open("rem_pokemon.txt", "w")
fp2.write(data[0] + data[1])
fp2.write("Hello")
fp2.close()

with open("info.csv", "w") as fp:
    fp.write(str([27, 42, 12, 89, -31014, 6, 999, -13, 24]))

