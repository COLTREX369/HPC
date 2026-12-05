CC = gcc
MPICC = mpicc
CFLAGS = -O3 -Wall

all: buffon_serial dartboard_serial buffon_mpi dartboard_mpi

buffon_serial: buffon_serial.c
	$(CC) $(CFLAGS) buffon_serial.c -o buffon_serial -lm

dartboard_serial: dartboard_serial.c
	$(CC) $(CFLAGS) dartboard_serial.c -o dartboard_serial

buffon_mpi: buffon_mpi.c
	$(MPICC) $(CFLAGS) buffon_mpi.c -o buffon_mpi -lm

dartboard_mpi: dartboard_mpi.c
	$(MPICC) $(CFLAGS) dartboard_mpi.c -o dartboard_mpi

clean:
	rm -f buffon_serial dartboard_serial buffon_mpi dartboard_mpi