CC = mpicc
CFLAGS = -O2 -Wall
TARGET = mul_mat
SRC = mul_mat.c

all: $(TARGET)

$(TARGET): $(SRC)
	$(CC) $(CFLAGS) $(SRC) -o $(TARGET)

clean:
	rm -f $(TARGET)