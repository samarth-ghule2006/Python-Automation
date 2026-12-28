########################################################
# File Handling Application Logic
########################################################

import csv


def WriteText(FilePath, Data):

    FilePath.write_text(Data, encoding="utf-8")


def ReadText(FilePath):

    return FilePath.read_text(encoding="utf-8")


def CountLines(FilePath):

    Data = ReadText(FilePath)

    return len(Data.splitlines())


def LoadRecords(FilePath):

    with FilePath.open("r", encoding="utf-8", newline="") as File:

        Reader = csv.DictReader(File)

        return list(Reader)