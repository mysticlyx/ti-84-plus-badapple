because this is for the ti84 plus (non se) the music isn't used
you will have to convert a mp4 to frames.bin the ones from the ti84plus se are to large
 1st install opencv if you don't already have it
"py -m pip install opencv-python numpy"
put your mp4 of badapple into the main directory then run
"py make_video.py"
make sure your mp4 is named "badapple.mp4" or it will not work
once ran it makes the videopages and frames.bin

build music asm if 1-4 not there
cd into the main file directory
then run "python util\audio.py music\badapple.mmp music\track1.asm music\track2.asm music\track3.asm music\track4.asm"
this will create 1-4 .asm files
4th run build.py

this was made with the help of ai, i am not a coder.

credit to https://github.com/fb39ca4/badapple-ti84 made the original project for ti-84-plus se and i just made it work for ti-84-plus non se

also works with ti83 plus since they are basically the same just depends on if it can fit
