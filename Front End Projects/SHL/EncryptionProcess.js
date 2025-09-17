const crypto = require("crypto");
const readlineSync = require("readline-sync");

class EncryptionProcess {
    static sBox = {
        "1101": "0000", "1011": "0001", "1001": "0010", "1111": "0011",
        "1010": "0100", "0000": "0101", "1110": "0110", "0001": "0111",
        "1100": "1000", "0011": "1001", "0111": "1010", "0100": "1011",
        "0110": "1100", "0010": "1101", "0101": "1110", "1000": "1111"
    };

    constructor() {
        let plaintext = readlineSync.question("Enter your plaintext: ");
        let IK = readlineSync.question("Enter your secret message: ");
        let salt = readlineSync.question("Enter your salt message: ");

        let L = 16;
        let info = "OutputKey_";
        let PRK = this.HKDF_Extract(IK, salt);
        let outputKeys = this.HKDF_Expand(PRK, info, L, 7);

        let binaryText = plaintext.split('').map(char => char.charCodeAt(0).toString(2).padStart(8, '0')).join('');
        let k = 0;
        let matrix = Array.from({ length: 8 }, () => Array(16).fill(0));

        for (let i = 0; i < 16; i++) {
            for (let j = 0; j < 8; j++) {
                if (k < binaryText.length) {
                    matrix[j][i] = parseInt(binaryText[k]);
                    k++;
                }
            }
        }

        for (let h = 0; h < 7; h++) {
            matrix = this.permutationMatrix(matrix);
            matrix = this.substitutionMatrix(matrix);
            matrix = this.transformationMatrix(matrix);
            matrix = this.functionBox(matrix, outputKeys[h]);
            matrix = this.permutationMatrix(matrix);
        }

        let encryptedBinary = "";
        for (let i = 0; i < 8; i++) {
            for (let j = 0; j < 16; j++) {
                encryptedBinary += matrix[i][j];
            }
        }
        console.log("Ciphertext: ", this.binaryToText(encryptedBinary));
    }

    static binaryToText(binaryString) {
        return binaryString.match(/.{1,8}/g).map(byte => String.fromCharCode(parseInt(byte, 2))).join('');
    }

    static HKDF_Extract(IK, salt) {
        return crypto.createHmac('sha256', salt).update(IK).digest();
    }

    static HKDF_Expand(PRK, info, L, numKeys) {
        let outputKeys = [];
        let T = Buffer.alloc(0);
        for (let i = 0; i < numKeys; i++) {
            T = crypto.createHmac('sha256', PRK).update(Buffer.concat([T, Buffer.from(info), Buffer.from([i + 1])])).digest();
            outputKeys.push(T.slice(0, L));
        }
        return outputKeys;
    }

    static shiftDown(matrix) {
        return matrix.map((row, i, arr) => arr[(i + 1) % arr.length]);
    }

    static shiftLeft(matrix) {
        return matrix.map(row => [...row.slice(1), row[0]]);
    }

    static permutationMatrix(matrix) {
        return this.shiftDown(this.shiftLeft(this.shiftDown(matrix)));
    }

    static substitutionMatrix(matrix) {
        for (let i = 0; i < 16; i++) {
            let upperBits = matrix.slice(0, 4).map(row => row[i]).join('');
            let lowerBits = matrix.slice(4, 8).map(row => row[i]).join('');
            let substitutedUpper = this.sBox[upperBits];
            let substitutedLower = this.sBox[lowerBits];
            for (let h = 0; h < 4; h++) {
                matrix[h][i] = substitutedUpper[h];
                matrix[h + 4][i] = substitutedLower[h];
            }
        }
        return matrix;
    }

    static transformationMatrix(matrix) {
        return matrix.map(row => row.map(bit => bit ^ 1));
    }

    static functionBox(matrix, outputKey) {
        let keyBinaryStr = outputKey.toString('binary').padStart(matrix.length * matrix[0].length, '0');
        let keyMatrix = Array.from({ length: matrix.length }, (_, i) =>
            keyBinaryStr.slice(i * matrix[0].length, (i + 1) * matrix[0].length).split('').map(Number)
        );
        return this.transformationMatrix(matrix.map((row, i) => row.map((bit, j) => bit ^ keyMatrix[i][j])));
    }
}

module.exports = EncryptionProcess;
