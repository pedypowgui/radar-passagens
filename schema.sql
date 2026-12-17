CREATE TABLE rotas (
    idRota INTEGER PRIMARY KEY AUTOINCREMENT,
    origem TEXT NOT NULL,
    destino TEXT NOT NULL
);

CREATE TABLE voos (
    idVoo INTEGER PRIMARY KEY AUTOINCREMENT,
    idRota INTEGER NOT NULL,
    data TEXT NOT NULL,
    companhia TEXT NOT NULL,
    numero_voo TEXT NOT NULL,

    FOREIGN KEY (idRota)
        REFERENCES rotas(idRota)
);

CREATE TABLE precos (
    idPreco INTEGER PRIMARY KEY AUTOINCREMENT,
    preco REAL NOT NULL,
    data_coleta TEXT NOT NULL
);

CREATE TABLE possui (
    idPreco INTEGER NOT NULL,
    idVoo INTEGER NOT NULL,

    PRIMARY KEY (idPreco, idVoo),

    FOREIGN KEY (idPreco)
        REFERENCES precos(idPreco),

    FOREIGN KEY (idVoo)
        REFERENCES voos(idVoo)
);