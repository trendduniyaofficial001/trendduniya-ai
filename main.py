2026-12-14T06:06:26.5347948Z ##[group]Run python main.py
python main.py
shell: /usr/bin/bash -e {0}
env:
  pythonLocation: /opt/hostedtoolcache/Python/3.11.18/x64
  PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib/pkgconfig
  Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
  Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
  Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.11.18/x64
  LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.11.18/x64/lib
  GEMINI_API_KEY: ***
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Short_2026-12-14_scenes/scene_00_frames/f_%04d.jpg':
  Duration: 00:00:06.83, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 540x960 [SAR 1:1 DAR 9:16], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x7076ac014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x5a80eb473f80] using SAR=1/1
[libx264 @ 0x5a80eb473f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5a80eb473f80] profile High, level 4.0, 4:2:0, 8-bit
[libx264 @ 0x5a80eb473f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14_scenes/scene_00.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=   57 fps=0.0 q=31.0 size=       0KiB time=00:00:01.83 bitrate=   0.2kbits/s speed=3.67x elapsed=0:00:00.50    
frame=  130 fps=130 q=31.0 size=       0KiB time=00:00:04.26 bitrate=   0.1kbits/s speed=4.27x elapsed=0:00:01.00    
[out#0/mp4 @ 0x5a80eb482380] video:323KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.935765%
frame=  205 fps=144 q=-1.0 Lsize=     326KiB time=00:00:06.76 bitrate= 395.1kbits/s speed=4.77x elapsed=0:00:01.41    
[libx264 @ 0x5a80eb473f80] frame I:1     Avg QP:19.42  size: 20416
[libx264 @ 0x5a80eb473f80] frame P:72    Avg QP:21.42  size:  3586
[libx264 @ 0x5a80eb473f80] frame B:132   Avg QP:25.41  size:   392
[libx264 @ 0x5a80eb473f80] consecutive B-frames:  0.5% 26.3% 43.9% 29.3%
[libx264 @ 0x5a80eb473f80] mb I  I16..4: 71.5% 22.3%  6.2%
[libx264 @ 0x5a80eb473f80] mb P  I16..4:  1.6%  0.4%  0.1%  P16..4:  3.0%  0.8%  0.3%  0.0%  0.0%    skip:93.7%
[libx264 @ 0x5a80eb473f80] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  1.4%  0.1%  0.0%  direct: 0.4%  skip:98.0%  L0:24.2% L1:74.6% BI: 1.2%
[libx264 @ 0x5a80eb473f80] 8x8 transform intra:21.1% inter:16.1%
[libx264 @ 0x5a80eb473f80] coded y,uvDC,uvAC intra: 11.7% 44.7% 27.0% inter: 0.2% 1.5% 0.8%
[libx264 @ 0x5a80eb473f80] i16 v,h,dc,p: 37% 54%  9%  0%
[libx264 @ 0x5a80eb473f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  3% 56% 27%  2%  6%  3%  1%  1%  1%
[libx264 @ 0x5a80eb473f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 22% 18% 31%  6%  7%  5%  3%  5%  3%
[libx264 @ 0x5a80eb473f80] i8c dc,h,v,p: 49% 36% 14%  1%
[libx264 @ 0x5a80eb473f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5a80eb473f80] kb/s:386.80
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=6.880,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Short_2026-12-14_scenes/sfx_00.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5b76d37027c0] video:0KiB audio:1185KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.006427%
size=    1185KiB time=00:00:06.88 bitrate=1411.3kbits/s speed= 656x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Short_2026-12-14_scenes/scene_01_frames/f_%04d.jpg':
  Duration: 00:00:07.25, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 540x960 [SAR 1:1 DAR 9:16], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x7eea84014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x5a50daf64f80] using SAR=1/1
[libx264 @ 0x5a50daf64f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5a50daf64f80] profile High, level 4.0, 4:2:0, 8-bit
[libx264 @ 0x5a50daf64f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14_scenes/scene_01.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=   59 fps=0.0 q=31.0 size=       0KiB time=00:00:01.93 bitrate=   0.2kbits/s speed=3.86x elapsed=0:00:00.50    
frame=  135 fps=135 q=31.0 size=       0KiB time=00:00:04.43 bitrate=   0.1kbits/s speed=4.43x elapsed=0:00:01.00    
[out#0/mp4 @ 0x5a50daf73380] video:342KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.925870%
frame=  218 fps=149 q=-1.0 Lsize=     346KiB time=00:00:07.20 bitrate= 393.1kbits/s speed=4.91x elapsed=0:00:01.46    
[libx264 @ 0x5a50daf64f80] frame I:1     Avg QP:19.38  size: 20523
[libx264 @ 0x5a50daf64f80] frame P:76    Avg QP:21.00  size:  3594
[libx264 @ 0x5a50daf64f80] frame B:141   Avg QP:25.42  size:   399
[libx264 @ 0x5a50daf64f80] consecutive B-frames:  0.5% 25.7% 42.7% 31.2%
[libx264 @ 0x5a50daf64f80] mb I  I16..4: 71.8% 22.3%  5.9%
[libx264 @ 0x5a50daf64f80] mb P  I16..4:  1.6%  0.4%  0.1%  P16..4:  3.0%  0.8%  0.3%  0.0%  0.0%    skip:93.7%
[libx264 @ 0x5a50daf64f80] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  1.4%  0.1%  0.0%  direct: 0.4%  skip:98.0%  L0:25.4% L1:73.4% BI: 1.2%
[libx264 @ 0x5a50daf64f80] 8x8 transform intra:21.0% inter:16.0%
[libx264 @ 0x5a50daf64f80] coded y,uvDC,uvAC intra: 11.8% 45.5% 27.6% inter: 0.2% 1.5% 0.8%
[libx264 @ 0x5a50daf64f80] i16 v,h,dc,p: 36% 54%  9%  0%
[libx264 @ 0x5a50daf64f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  3% 56% 27%  2%  6%  3%  1%  1%  1%
[libx264 @ 0x5a50daf64f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 20% 18% 31%  6%  7%  6%  4%  5%  3%
[libx264 @ 0x5a50daf64f80] i8c dc,h,v,p: 49% 36% 14%  1%
[libx264 @ 0x5a50daf64f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5a50daf64f80] kb/s:385.23
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=7.285,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Short_2026-12-14_scenes/sfx_01.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x578510de57c0] video:0KiB audio:1255KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.006070%
size=    1255KiB time=00:00:07.28 bitrate=1411.3kbits/s speed= 680x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Short_2026-12-14_scenes/scene_02_frames/f_%04d.jpg':
  Duration: 00:00:09.08, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 540x960 [SAR 1:1 DAR 9:16], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x783c98014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x56ffc0601f80] using SAR=1/1
[libx264 @ 0x56ffc0601f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x56ffc0601f80] profile High, level 4.0, 4:2:0, 8-bit
[libx264 @ 0x56ffc0601f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14_scenes/scene_02.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=   60 fps=0.0 q=31.0 size=       0KiB time=00:00:01.93 bitrate=   0.2kbits/s speed=3.87x elapsed=0:00:00.50    
frame=  138 fps=138 q=31.0 size=       0KiB time=00:00:04.53 bitrate=   0.1kbits/s speed=4.53x elapsed=0:00:01.00    
frame=  213 fps=142 q=31.0 size=     256KiB time=00:00:07.03 bitrate= 298.2kbits/s speed=4.68x elapsed=0:00:01.50    
[out#0/mp4 @ 0x56ffc0610380] video:450KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.837397%
frame=  273 fps=150 q=-1.0 Lsize=     454KiB time=00:00:09.03 bitrate= 411.9kbits/s speed=4.97x elapsed=0:00:01.81    
[libx264 @ 0x56ffc0601f80] frame I:2     Avg QP:18.18  size: 24798
[libx264 @ 0x56ffc0601f80] frame P:94    Avg QP:21.44  size:  3618
[libx264 @ 0x56ffc0601f80] frame B:177   Avg QP:25.43  size:   400
[libx264 @ 0x56ffc0601f80] consecutive B-frames:  0.7% 24.9% 40.7% 33.7%
[libx264 @ 0x56ffc0601f80] mb I  I16..4: 75.9% 17.3%  6.9%
[libx264 @ 0x56ffc0601f80] mb P  I16..4:  1.6%  0.4%  0.1%  P16..4:  3.0%  0.8%  0.3%  0.0%  0.0%    skip:93.7%
[libx264 @ 0x56ffc0601f80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  1.4%  0.1%  0.0%  direct: 0.4%  skip:98.0%  L0:26.5% L1:72.4% BI: 1.1%
[libx264 @ 0x56ffc0601f80] 8x8 transform intra:18.6% inter:16.3%
[libx264 @ 0x56ffc0601f80] coded y,uvDC,uvAC intra: 11.7% 39.5% 24.3% inter: 0.2% 1.5% 0.8%
[libx264 @ 0x56ffc0601f80] i16 v,h,dc,p: 38% 54%  8%  0%
[libx264 @ 0x56ffc0601f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  3% 58% 26%  2%  6%  3%  1%  1%  1%
[libx264 @ 0x56ffc0601f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 24% 19% 26%  5%  7%  6%  4%  5%  4%
[libx264 @ 0x56ffc0601f80] i8c dc,h,v,p: 50% 37% 12%  1%
[libx264 @ 0x56ffc0601f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x56ffc0601f80] kb/s:404.85
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=9.106,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Short_2026-12-14_scenes/sfx_02.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5e1ddc6db7c0] video:0KiB audio:1569KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.004856%
size=    1569KiB time=00:00:09.10 bitrate=1411.3kbits/s speed= 755x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Short_2026-12-14_scenes/scene_03_frames/f_%04d.jpg':
  Duration: 00:00:07.25, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 540x960 [SAR 1:1 DAR 9:16], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x73e6d8014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x5675ee41cf80] using SAR=1/1
[libx264 @ 0x5675ee41cf80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5675ee41cf80] profile High, level 4.0, 4:2:0, 8-bit
[libx264 @ 0x5675ee41cf80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14_scenes/scene_03.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=   60 fps=0.0 q=31.0 size=       0KiB time=00:00:01.93 bitrate=   0.2kbits/s speed=3.86x elapsed=0:00:00.50    
frame=  136 fps=136 q=31.0 size=       0KiB time=00:00:04.50 bitrate=   0.1kbits/s speed= 4.5x elapsed=0:00:01.00    
[out#0/mp4 @ 0x5675ee42b380] video:342KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.925715%
frame=  218 fps=151 q=-1.0 Lsize=     346KiB time=00:00:07.20 bitrate= 393.2kbits/s speed=4.98x elapsed=0:00:01.44    
[libx264 @ 0x5675ee41cf80] frame I:1     Avg QP:19.36  size: 20581
[libx264 @ 0x5675ee41cf80] frame P:76    Avg QP:21.34  size:  3594
[libx264 @ 0x5675ee41cf80] frame B:141   Avg QP:25.42  size:   399
[libx264 @ 0x5675ee41cf80] consecutive B-frames:  0.5% 25.7% 42.7% 31.2%
[libx264 @ 0x5675ee41cf80] mb I  I16..4: 72.0% 22.3%  5.7%
[libx264 @ 0x5675ee41cf80] mb P  I16..4:  1.6%  0.4%  0.1%  P16..4:  3.0%  0.8%  0.3%  0.0%  0.0%    skip:93.7%
[libx264 @ 0x5675ee41cf80] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  1.4%  0.1%  0.0%  direct: 0.4%  skip:98.0%  L0:25.4% L1:73.4% BI: 1.2%
[libx264 @ 0x5675ee41cf80] 8x8 transform intra:21.0% inter:16.0%
[libx264 @ 0x5675ee41cf80] coded y,uvDC,uvAC intra: 11.7% 45.6% 27.6% inter: 0.2% 1.5% 0.8%
[libx264 @ 0x5675ee41cf80] i16 v,h,dc,p: 36% 54%  9%  0%
[libx264 @ 0x5675ee41cf80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  3% 56% 27%  2%  6%  3%  1%  1%  1%
[libx264 @ 0x5675ee41cf80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 19% 18% 31%  6%  8%  6%  4%  5%  3%
[libx264 @ 0x5675ee41cf80] i8c dc,h,v,p: 49% 36% 14%  1%
[libx264 @ 0x5675ee41cf80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5675ee41cf80] kb/s:385.29
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=7.285,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Short_2026-12-14_scenes/sfx_03.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5ce638c6d7c0] video:0KiB audio:1255KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.006070%
size=    1255KiB time=00:00:07.28 bitrate=1411.3kbits/s speed= 625x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Short_2026-12-14_scenes/scene_04_frames/f_%04d.jpg':
  Duration: 00:00:09.25, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 540x960 [SAR 1:1 DAR 9:16], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x78aadc014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x62c0a200ef80] using SAR=1/1
[libx264 @ 0x62c0a200ef80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x62c0a200ef80] profile High, level 4.0, 4:2:0, 8-bit
[libx264 @ 0x62c0a200ef80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14_scenes/scene_04.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=   57 fps=0.0 q=31.0 size=       0KiB time=00:00:01.83 bitrate=   0.2kbits/s speed=3.67x elapsed=0:00:00.50    
frame=  135 fps=135 q=31.0 size=       0KiB time=00:00:04.43 bitrate=   0.1kbits/s speed=4.43x elapsed=0:00:01.00    
frame=  210 fps=140 q=31.0 size=     256KiB time=00:00:06.93 bitrate= 302.5kbits/s speed=4.62x elapsed=0:00:01.50    
[out#0/mp4 @ 0x62c0a201d380] video:458KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.837409%
frame=  278 fps=149 q=-1.0 Lsize=     462KiB time=00:00:09.20 bitrate= 411.5kbits/s speed=4.94x elapsed=0:00:01.86    
[libx264 @ 0x62c0a200ef80] frame I:2     Avg QP:18.12  size: 24859
[libx264 @ 0x62c0a200ef80] frame P:95    Avg QP:21.07  size:  3628
[libx264 @ 0x62c0a200ef80] frame B:181   Avg QP:25.37  size:   410
[libx264 @ 0x62c0a200ef80] consecutive B-frames:  0.7% 24.5% 38.8% 36.0%
[libx264 @ 0x62c0a200ef80] mb I  I16..4: 76.3% 17.3%  6.4%
[libx264 @ 0x62c0a200ef80] mb P  I16..4:  1.6%  0.4%  0.1%  P16..4:  3.0%  0.8%  0.3%  0.0%  0.0%    skip:93.7%
[libx264 @ 0x62c0a200ef80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  1.5%  0.1%  0.0%  direct: 0.4%  skip:98.0%  L0:27.5% L1:71.3% BI: 1.2%
[libx264 @ 0x62c0a200ef80] 8x8 transform intra:18.6% inter:16.4%
[libx264 @ 0x62c0a200ef80] coded y,uvDC,uvAC intra: 11.5% 39.8% 24.2% inter: 0.2% 1.5% 0.8%
[libx264 @ 0x62c0a200ef80] i16 v,h,dc,p: 37% 55%  8%  0%
[libx264 @ 0x62c0a200ef80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  3% 58% 26%  2%  6%  3%  1%  1%  1%
[libx264 @ 0x62c0a200ef80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 21% 20% 27%  6%  8%  6%  4%  5%  4%
[libx264 @ 0x62c0a200ef80] i8c dc,h,v,p: 50% 37% 12%  1%
[libx264 @ 0x62c0a200ef80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x62c0a200ef80] kb/s:404.57
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=9.308,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Short_2026-12-14_scenes/sfx_04.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x63ef3558e7c0] video:0KiB audio:1603KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.004751%
size=    1604KiB time=00:00:09.30 bitrate=1411.3kbits/s speed= 724x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
[mov,mp4,m4a,3gp,3g2,mj2 @ 0x64288dbdd340] Auto-inserting h264_mp4toannexb bitstream filter
Input #0, concat, from 'output/TrendDuniya_Short_2026-12-14_scenes/video_concat.txt':
  Duration: N/A, start: 0.000000, bitrate: 387 kb/s
  Stream #0:0(und): Video: h264 (High) (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], 387 kb/s, 30 fps, 30 tbr, 15360 tbn
    Metadata:
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
      encoder         : Lavc62.11.100 libx264
Stream mapping:
  Stream #0:0 -> #0:0 (copy)
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14_scenes/joined_video.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0(und): Video: h264 (High) (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 387 kb/s, 30 fps, 30 tbr, 15360 tbn
    Metadata:
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
      encoder         : Lavc62.11.100 libx264
Press [q] to stop, [?] for help
[mov,mp4,m4a,3gp,3g2,mj2 @ 0x64288dbdd340] Auto-inserting h264_mp4toannexb bitstream filter
    Last message repeated 3 times
[out#0/mp4 @ 0x64288dbfde80] video:1917KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.708475%
frame= 1192 fps=0.0 q=-1.0 Lsize=    1931KiB time=00:00:39.66 bitrate= 398.7kbits/s speed=1.02e+03x elapsed=0:00:00.03    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
[aist#0:0/pcm_s16le @ 0x5c858df201c0] Guessed Channel Layout: stereo
Input #0, concat, from 'output/TrendDuniya_Short_2026-12-14_scenes/sfx_concat.txt':
  Duration: N/A, start: 0.000000, bitrate: 1411 kb/s
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (copy)
Output #0, wav, to 'output/TrendDuniya_Short_2026-12-14_scenes/joined_sfx.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
Press [q] to stop, [?] for help
[out#0/wav @ 0x5c858df20380] video:0KiB audio:6867KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.001109%
size=    6867KiB time=00:00:39.86 bitrate=1411.2kbits/s speed= 352x elapsed=0:00:00.11    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'sine=frequency=110:sample_rate=44100:duration=41.864':
  Duration: N/A, start: 0.000000, bitrate: 705 kb/s
  Stream #0:0: Audio: pcm_s16le, 44100 Hz, mono, s16, 705 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_s16le (native) -> mp3 (libmp3lame))
Press [q] to stop, [?] for help
Output #0, mp3, to 'output/TrendDuniya_Short_2026-12-14_scenes/ambient.mp3':
  Metadata:
    TSSE            : Lavf62.3.100
  Stream #0:0: Audio: mp3, 44100 Hz, stereo, fltp
    Metadata:
      encoder         : Lavc62.11.100 libmp3lame
[out#0/mp3 @ 0x5bbbff19c180] video:0KiB audio:655KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.037589%
size=     655KiB time=00:00:41.86 bitrate= 128.2kbits/s speed= 170x elapsed=0:00:00.24    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, mov,mp4,m4a,3gp,3g2,mj2, from 'output/TrendDuniya_Short_2026-12-14_scenes/joined_video.mp4':
  Metadata:
    major_brand     : isom
    minor_version   : 512
    compatible_brands: isomiso2avc1mp41
    encoder         : Lavf62.3.100
  Duration: 00:00:39.73, start: 0.000000, bitrate: 398 kb/s
  Stream #0:0[0x1](und): Video: h264 (High) (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], 395 kb/s, 30 fps, 30 tbr, 15360 tbn (default)
    Metadata:
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
      encoder         : Lavc62.11.100 libx264
[mp3 @ 0x5fbfb2b42940] Estimating duration from bitrate, this may be inaccurate
Input #1, mp3, from 'output/short.mp3':
  Duration: 00:00:39.86, start: 0.000000, bitrate: 48 kb/s
  Stream #1:0: Audio: mp3 (mp3float), 24000 Hz, mono, fltp, 48 kb/s
[aist#2:0/pcm_s16le @ 0x5fbfb2b5ca00] Guessed Channel Layout: stereo
Input #2, wav, from 'output/TrendDuniya_Short_2026-12-14_scenes/joined_sfx.wav':
  Metadata:
    encoder         : Lavf62.3.100
  Duration: 00:00:39.86, bitrate: 1411 kb/s
  Stream #2:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
Input #3, mp3, from 'output/TrendDuniya_Short_2026-12-14_scenes/ambient.mp3':
  Metadata:
    encoder         : Lavf62.3.100
  Duration: 00:00:41.86, start: 0.025057, bitrate: 128 kb/s
  Stream #3:0: Audio: mp3 (mp3float), 44100 Hz, stereo, fltp, 128 kb/s, start 0.025057
    Metadata:
      encoder         : Lavc62.11
Stream mapping:
  Stream #1:0 (mp3float) -> volume:default
  Stream #2:0 (pcm_s16le) -> volume:default
  Stream #3:0 (mp3float) -> volume:default
  Stream #0:0 -> #0:0 (h264 (native) -> h264 (libx264))
  amix:default -> Stream #0:1 (aac)
Press [q] to stop, [?] for help
[aac @ 0x5fbfb3178b40] Too many bits 6826.666667 > 6144 per frame requested, clamping to max
[libx264 @ 0x5fbfb2bd03c0] using SAR=1/1
[libx264 @ 0x5fbfb2bd03c0] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5fbfb2bd03c0] profile High, level 4.0, 4:2:0, 8-bit
[libx264 @ 0x5fbfb2bd03c0] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=24.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Short_2026-12-14.mp4':
  Metadata:
    major_brand     : isom
    minor_version   : 512
    compatible_brands: isomiso2avc1mp41
    encoder         : Lavf62.3.100
  Stream #0:0(und): Video: h264 (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1080x1920 [SAR 1:1 DAR 9:16], q=2-31, 30 fps, 15360 tbn (default)
    Metadata:
      encoder         : Lavc62.11.100 libx264
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
  Stream #0:1: Audio: aac (LC) (mp4a / 0x6134706D), 24000 Hz, mono, fltp, 144 kb/s
    Metadata:
      encoder         : Lavc62.11.100 aac
frame=   50 fps=0.0 q=30.0 size=       0KiB time=00:00:01.45 bitrate=   0.3kbits/s speed= 2.9x elapsed=0:00:00.50    
frame=  120 fps=120 q=30.0 size=       0KiB time=00:00:03.71 bitrate=   0.1kbits/s speed= 3.7x elapsed=0:00:01.00    
frame=  189 fps=126 q=30.0 size=     256KiB time=00:00:06.23 bitrate= 336.5kbits/s speed=4.15x elapsed=0:00:01.50    
frame=  257 fps=128 q=30.0 size=     512KiB time=00:00:08.53 bitrate= 491.6kbits/s speed=4.26x elapsed=0:00:02.00    
frame=  327 fps=131 q=30.0 size=     512KiB time=00:00:10.83 bitrate= 387.2kbits/s speed=4.33x elapsed=0:00:02.50    
frame=  395 fps=132 q=30.0 size=     768KiB time=00:00:13.10 bitrate= 480.3kbits/s speed=4.36x elapsed=0:00:03.00    
frame=  466 fps=133 q=30.0 size=     768KiB time=00:00:15.40 bitrate= 408.5kbits/s speed= 4.4x elapsed=0:00:03.50    
frame=  536 fps=134 q=30.0 size=    1024KiB time=00:00:17.80 bitrate= 471.3kbits/s speed=4.45x elapsed=0:00:04.00    
frame=  606 fps=135 q=30.0 size=    1024KiB time=00:00:19.96 bitrate= 420.1kbits/s speed=4.43x elapsed=0:00:04.50    
frame=  674 fps=135 q=30.0 size=    1280KiB time=00:00:22.40 bitrate= 468.1kbits/s speed=4.48x elapsed=0:00:05.00    
frame=  745 fps=135 q=30.0 size=    1280KiB time=00:00:24.76 bitrate= 423.4kbits/s speed= 4.5x elapsed=0:00:05.50    
frame=  816 fps=136 q=30.0 size=    1536KiB time=00:00:27.16 bitrate= 463.2kbits/s speed=4.52x elapsed=0:00:06.00    
frame=  884 fps=136 q=30.0 size=    1792KiB time=00:00:29.40 bitrate= 499.3kbits/s speed=4.52x elapsed=0:00:06.50    
frame=  957 fps=137 q=30.0 size=    1792KiB time=00:00:31.83 bitrate= 461.2kbits/s speed=4.54x elapsed=0:00:07.00    
frame= 1027 fps=137 q=30.0 size=    2048KiB time=00:00:34.16 bitrate= 491.1kbits/s speed=4.55x elapsed=0:00:07.50    
frame= 1089 fps=136 q=30.0 size=    2048KiB time=00:00:36.23 bitrate= 463.0kbits/s speed=4.52x elapsed=0:00:08.00    
frame= 1147 fps=135 q=30.0 size=    2304KiB time=00:00:38.16 bitrate= 494.5kbits/s speed=4.48x elapsed=0:00:08.51    
[mp4 @ 0x5fbfb2bc9e40] Starting second pass: moving the moov atom to the beginning of the file
[out#0/mp4 @ 0x5fbfb2b3c580] video:1977KiB audio:446KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.277614%
frame= 1192 fps=136 q=-1.0 Lsize=    2454KiB time=00:00:39.66 bitrate= 506.7kbits/s speed=4.52x elapsed=0:00:08.77    
[libx264 @ 0x5fbfb2bd03c0] frame I:5     Avg QP:15.36  size: 24947
[libx264 @ 0x5fbfb2bd03c0] frame P:463   Avg QP:18.95  size:  3596
[libx264 @ 0x5fbfb2bd03c0] frame B:724   Avg QP:23.19  size:   323
[libx264 @ 0x5fbfb2bd03c0] consecutive B-frames:  3.2% 31.7% 47.3% 17.8%
[libx264 @ 0x5fbfb2bd03c0] mb I  I16..4: 86.6%  6.7%  6.7%
[libx264 @ 0x5fbfb2bd03c0] mb P  I16..4:  1.5%  0.3%  0.1%  P16..4:  3.9%  0.8%  0.4%  0.0%  0.0%    skip:93.0%
[libx264 @ 0x5fbfb2bd03c0] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  1.4%  0.1%  0.0%  direct: 0.4%  skip:98.1%  L0:19.1% L1:80.1% BI: 0.8%
[libx264 @ 0x5fbfb2bd03c0] 8x8 transform intra:13.4% inter:5.3%
[libx264 @ 0x5fbfb2bd03c0] coded y,uvDC,uvAC intra: 10.5% 52.7% 29.6% inter: 0.2% 1.9% 0.7%
[libx264 @ 0x5fbfb2bd03c0] i16 v,h,dc,p: 34% 58%  7%  1%
[libx264 @ 0x5fbfb2bd03c0] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 35% 39%  2%  8%  5%  2%  2%  1%
[libx264 @ 0x5fbfb2bd03c0] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 22% 19% 30%  6%  7%  6%  3%  4%  3%
[libx264 @ 0x5fbfb2bd03c0] i8c dc,h,v,p: 51% 34% 14%  1%
[libx264 @ 0x5fbfb2bd03c0] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5fbfb2bd03c0] kb/s:407.44
[aac @ 0x5fbfb3178b40] Qavg: 65372.336
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_00_frames/f_%04d.jpg':
  Duration: 00:00:12.67, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x7c312c014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x6197f6e06f80] using SAR=1/1
[libx264 @ 0x6197f6e06f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x6197f6e06f80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x6197f6e06f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_00.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  133 fps=0.0 q=31.0 size=       0KiB time=00:00:04.36 bitrate=   0.1kbits/s speed=8.73x elapsed=0:00:00.50    
frame=  283 fps=283 q=31.0 size=     256KiB time=00:00:09.36 bitrate= 223.9kbits/s speed=9.37x elapsed=0:00:01.00    
[out#0/mp4 @ 0x6197f6e15380] video:405KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.167923%
frame=  380 fps=299 q=-1.0 Lsize=     410KiB time=00:00:12.60 bitrate= 266.6kbits/s speed=9.91x elapsed=0:00:01.27    
[libx264 @ 0x6197f6e06f80] frame I:2     Avg QP:18.91  size: 18526
[libx264 @ 0x6197f6e06f80] frame P:150   Avg QP:25.59  size:  2341
[libx264 @ 0x6197f6e06f80] frame B:228   Avg QP:30.37  size:   115
[libx264 @ 0x6197f6e06f80] consecutive B-frames:  0.5% 38.9% 58.4%  2.1%
[libx264 @ 0x6197f6e06f80] mb I  I16..4: 62.9% 26.4% 10.7%
[libx264 @ 0x6197f6e06f80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  2.9%  1.8%  0.8%  0.0%  0.0%    skip:91.1%
[libx264 @ 0x6197f6e06f80] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  2.1%  0.1%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.7% L1:96.7% BI: 0.5%
[libx264 @ 0x6197f6e06f80] 8x8 transform intra:28.5% inter:2.2%
[libx264 @ 0x6197f6e06f80] coded y,uvDC,uvAC intra: 19.8% 39.1% 31.4% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x6197f6e06f80] i16 v,h,dc,p: 50% 46%  4%  0%
[libx264 @ 0x6197f6e06f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 69% 24%  0%  0%  0%  1%  0%  1%
[libx264 @ 0x6197f6e06f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 19% 29% 29%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x6197f6e06f80] i8c dc,h,v,p: 65% 23% 11%  1%
[libx264 @ 0x6197f6e06f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x6197f6e06f80] kb/s:261.74
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=12.733,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_00.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x6303fba677c0] video:0KiB audio:2193KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.003473%
size=    2194KiB time=00:00:12.73 bitrate=1411.2kbits/s speed= 679x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_01_frames/f_%04d.jpg':
  Duration: 00:00:15.42, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x78eb14014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x5735ce3b6f80] using SAR=1/1
[libx264 @ 0x5735ce3b6f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5735ce3b6f80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x5735ce3b6f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_01.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  133 fps=0.0 q=31.0 size=       0KiB time=00:00:04.36 bitrate=   0.1kbits/s speed=8.73x elapsed=0:00:00.50    
frame=  284 fps=284 q=31.0 size=     256KiB time=00:00:09.40 bitrate= 223.1kbits/s speed= 9.4x elapsed=0:00:01.00    
frame=  443 fps=295 q=31.0 size=     256KiB time=00:00:14.70 bitrate= 142.7kbits/s speed= 9.8x elapsed=0:00:01.50    
[out#0/mp4 @ 0x5735ce3c5380] video:489KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.140733%
frame=  463 fps=302 q=-1.0 Lsize=     494KiB time=00:00:15.36 bitrate= 263.5kbits/s speed=  10x elapsed=0:00:01.53    
[libx264 @ 0x5735ce3b6f80] frame I:2     Avg QP:18.95  size: 19532
[libx264 @ 0x5735ce3b6f80] frame P:183   Avg QP:25.63  size:  2342
[libx264 @ 0x5735ce3b6f80] frame B:278   Avg QP:30.44  size:   115
[libx264 @ 0x5735ce3b6f80] consecutive B-frames:  0.4% 38.9% 59.0%  1.7%
[libx264 @ 0x5735ce3b6f80] mb I  I16..4: 61.7% 27.0% 11.3%
[libx264 @ 0x5735ce3b6f80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  3.0%  1.8%  0.8%  0.0%  0.0%    skip:91.1%
[libx264 @ 0x5735ce3b6f80] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  2.0%  0.1%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.5% L1:97.0% BI: 0.5%
[libx264 @ 0x5735ce3b6f80] 8x8 transform intra:28.7% inter:2.2%
[libx264 @ 0x5735ce3b6f80] coded y,uvDC,uvAC intra: 20.0% 40.6% 32.6% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x5735ce3b6f80] i16 v,h,dc,p: 50% 46%  4%  0%
[libx264 @ 0x5735ce3b6f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 68% 25%  0%  0%  0%  1%  0%  0%
[libx264 @ 0x5735ce3b6f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 18% 28% 30%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x5735ce3b6f80] i8c dc,h,v,p: 64% 24% 12%  1%
[libx264 @ 0x5735ce3b6f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5735ce3b6f80] kb/s:259.03
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=15.434,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_01.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5ebbf2a837c0] video:0KiB audio:2659KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.002865%
size=    2659KiB time=00:00:15.43 bitrate=1411.2kbits/s speed= 608x elapsed=0:00:00.02    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_02_frames/f_%04d.jpg':
  Duration: 00:00:14.58, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x7050c4014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x61c8eb162f80] using SAR=1/1
[libx264 @ 0x61c8eb162f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x61c8eb162f80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x61c8eb162f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_02.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  128 fps=0.0 q=31.0 size=       0KiB time=00:00:04.20 bitrate=   0.1kbits/s speed= 8.4x elapsed=0:00:00.50    
frame=  278 fps=278 q=31.0 size=     256KiB time=00:00:09.20 bitrate= 228.0kbits/s speed= 9.2x elapsed=0:00:01.00    
[out#0/mp4 @ 0x61c8eb171380] video:462KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.151067%
frame=  438 fps=294 q=-1.0 Lsize=     468KiB time=00:00:14.53 bitrate= 263.5kbits/s speed=9.77x elapsed=0:00:01.48    
[libx264 @ 0x61c8eb162f80] frame I:2     Avg QP:18.85  size: 18803
[libx264 @ 0x61c8eb162f80] frame P:173   Avg QP:25.71  size:  2339
[libx264 @ 0x61c8eb162f80] frame B:263   Avg QP:30.32  size:   115
[libx264 @ 0x61c8eb162f80] consecutive B-frames:  0.5% 38.8% 58.9%  1.8%
[libx264 @ 0x61c8eb162f80] mb I  I16..4: 62.7% 26.4% 10.9%
[libx264 @ 0x61c8eb162f80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  2.9%  1.8%  0.8%  0.0%  0.0%    skip:91.2%
[libx264 @ 0x61c8eb162f80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  2.0%  0.1%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.6% L1:96.9% BI: 0.5%
[libx264 @ 0x61c8eb162f80] 8x8 transform intra:28.6% inter:2.2%
[libx264 @ 0x61c8eb162f80] coded y,uvDC,uvAC intra: 19.8% 40.0% 32.2% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x61c8eb162f80] i16 v,h,dc,p: 50% 46%  4%  0%
[libx264 @ 0x61c8eb162f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 68% 25%  0%  0%  0%  1%  0%  0%
[libx264 @ 0x61c8eb162f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 18% 28% 30%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x61c8eb162f80] i8c dc,h,v,p: 64% 24% 12%  1%
[libx264 @ 0x61c8eb162f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x61c8eb162f80] kb/s:258.97
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=14.662,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_02.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5c45c402b7c0] video:0KiB audio:2526KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.003016%
size=    2526KiB time=00:00:14.66 bitrate=1411.2kbits/s speed= 726x elapsed=0:00:00.02    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_03_frames/f_%04d.jpg':
  Duration: 00:00:15.75, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x78c8e4014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x57a998809f80] using SAR=1/1
[libx264 @ 0x57a998809f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x57a998809f80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x57a998809f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_03.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  133 fps=0.0 q=31.0 size=       0KiB time=00:00:04.36 bitrate=   0.1kbits/s speed=8.73x elapsed=0:00:00.50    
frame=  280 fps=280 q=31.0 size=     256KiB time=00:00:09.30 bitrate= 225.5kbits/s speed= 9.3x elapsed=0:00:01.00    
frame=  430 fps=286 q=31.0 size=     256KiB time=00:00:14.30 bitrate= 146.7kbits/s speed=9.53x elapsed=0:00:01.50    
[out#0/mp4 @ 0x57a998818380] video:498KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.138800%
frame=  473 fps=297 q=-1.0 Lsize=     504KiB time=00:00:15.70 bitrate= 263.0kbits/s speed=9.86x elapsed=0:00:01.59    
[libx264 @ 0x57a998809f80] frame I:2     Avg QP:18.92  size: 19604
[libx264 @ 0x57a998809f80] frame P:187   Avg QP:25.52  size:  2342
[libx264 @ 0x57a998809f80] frame B:284   Avg QP:30.45  size:   115
[libx264 @ 0x57a998809f80] consecutive B-frames:  0.4% 38.9% 59.0%  1.7%
[libx264 @ 0x57a998809f80] mb I  I16..4: 62.1% 26.5% 11.4%
[libx264 @ 0x57a998809f80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  3.0%  1.8%  0.8%  0.0%  0.0%    skip:91.2%
[libx264 @ 0x57a998809f80] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  2.0%  0.1%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.5% L1:97.0% BI: 0.5%
[libx264 @ 0x57a998809f80] 8x8 transform intra:28.5% inter:2.2%
[libx264 @ 0x57a998809f80] coded y,uvDC,uvAC intra: 19.9% 40.9% 32.7% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x57a998809f80] i16 v,h,dc,p: 50% 46%  4%  0%
[libx264 @ 0x57a998809f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 68% 25%  0%  0%  0%  1%  0%  0%
[libx264 @ 0x57a998809f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 18% 28% 31%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x57a998809f80] i8c dc,h,v,p: 64% 24% 12%  1%
[libx264 @ 0x57a998809f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x57a998809f80] kb/s:258.62
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=15.820,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_03.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5fda5c0067c0] video:0KiB audio:2725KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.002795%
size=    2725KiB time=00:00:15.82 bitrate=1411.2kbits/s speed= 693x elapsed=0:00:00.02    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_04_frames/f_%04d.jpg':
  Duration: 00:00:13.08, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x75ed20014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x56e6d3cd3f80] using SAR=1/1
[libx264 @ 0x56e6d3cd3f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x56e6d3cd3f80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x56e6d3cd3f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_04.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  135 fps=0.0 q=31.0 size=       0KiB time=00:00:04.43 bitrate=   0.1kbits/s speed=8.87x elapsed=0:00:00.50    
frame=  285 fps=285 q=31.0 size=     256KiB time=00:00:09.43 bitrate= 222.4kbits/s speed=9.43x elapsed=0:00:01.00    
[out#0/mp4 @ 0x56e6d3ce2380] video:418KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.164231%
frame=  393 fps=300 q=-1.0 Lsize=     423KiB time=00:00:13.03 bitrate= 265.6kbits/s speed=9.96x elapsed=0:00:01.30    
[libx264 @ 0x56e6d3cd3f80] frame I:2     Avg QP:18.83  size: 18490
[libx264 @ 0x56e6d3cd3f80] frame P:155   Avg QP:25.70  size:  2341
[libx264 @ 0x56e6d3cd3f80] frame B:236   Avg QP:30.41  size:   115
[libx264 @ 0x56e6d3cd3f80] consecutive B-frames:  0.5% 38.7% 58.8%  2.0%
[libx264 @ 0x56e6d3cd3f80] mb I  I16..4: 63.0% 26.4% 10.7%
[libx264 @ 0x56e6d3cd3f80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  2.9%  1.8%  0.8%  0.0%  0.0%    skip:91.1%
[libx264 @ 0x56e6d3cd3f80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  2.0%  0.0%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.7% L1:96.8% BI: 0.5%
[libx264 @ 0x56e6d3cd3f80] 8x8 transform intra:28.6% inter:2.2%
[libx264 @ 0x56e6d3cd3f80] coded y,uvDC,uvAC intra: 19.6% 39.1% 31.4% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x56e6d3cd3f80] i16 v,h,dc,p: 50% 46%  4%  0%
[libx264 @ 0x56e6d3cd3f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 68% 24%  0%  0%  0%  1%  0%  1%
[libx264 @ 0x56e6d3cd3f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 19% 28% 29%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x56e6d3cd3f80] i8c dc,h,v,p: 65% 23% 11%  1%
[libx264 @ 0x56e6d3cd3f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x56e6d3cd3f80] kb/s:260.81
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=13.119,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_04.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x6231bc57f7c0] video:0KiB audio:2260KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.003371%
size=    2260KiB time=00:00:13.11 bitrate=1411.2kbits/s speed= 621x elapsed=0:00:00.02    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_05_frames/f_%04d.jpg':
  Duration: 00:00:13.08, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x78a39c014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x5cedf1c85f80] using SAR=1/1
[libx264 @ 0x5cedf1c85f80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5cedf1c85f80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x5cedf1c85f80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_05.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  130 fps=0.0 q=31.0 size=       0KiB time=00:00:04.26 bitrate=   0.1kbits/s speed=8.53x elapsed=0:00:00.50    
frame=  280 fps=280 q=31.0 size=     256KiB time=00:00:09.26 bitrate= 226.4kbits/s speed=9.25x elapsed=0:00:01.00    
[out#0/mp4 @ 0x5cedf1c94380] video:418KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.162139%
frame=  393 fps=294 q=-1.0 Lsize=     423KiB time=00:00:13.03 bitrate= 266.1kbits/s speed=9.76x elapsed=0:00:01.33    
[libx264 @ 0x5cedf1c85f80] frame I:2     Avg QP:18.88  size: 18840
[libx264 @ 0x5cedf1c85f80] frame P:155   Avg QP:25.61  size:  2341
[libx264 @ 0x5cedf1c85f80] frame B:236   Avg QP:30.41  size:   115
[libx264 @ 0x5cedf1c85f80] consecutive B-frames:  0.5% 38.7% 58.8%  2.0%
[libx264 @ 0x5cedf1c85f80] mb I  I16..4: 62.8% 26.2% 10.9%
[libx264 @ 0x5cedf1c85f80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  3.0%  1.8%  0.8%  0.0%  0.0%    skip:91.1%
[libx264 @ 0x5cedf1c85f80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  2.0%  0.0%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.7% L1:96.8% BI: 0.5%
[libx264 @ 0x5cedf1c85f80] 8x8 transform intra:28.6% inter:2.2%
[libx264 @ 0x5cedf1c85f80] coded y,uvDC,uvAC intra: 19.7% 39.1% 31.4% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x5cedf1c85f80] i16 v,h,dc,p: 49% 46%  4%  0%
[libx264 @ 0x5cedf1c85f80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 68% 24%  0%  0%  0%  1%  0%  1%
[libx264 @ 0x5cedf1c85f80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 18% 28% 30%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x5cedf1c85f80] i8c dc,h,v,p: 65% 23% 11%  1%
[libx264 @ 0x5cedf1c85f80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5cedf1c85f80] kb/s:261.28
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=13.119,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_05.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5594538577c0] video:0KiB audio:2260KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.003371%
size=    2260KiB time=00:00:13.11 bitrate=1411.2kbits/s speed= 707x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_06_frames/f_%04d.jpg':
  Duration: 00:00:11.92, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x7ff41c014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x55fcd450af80] using SAR=1/1
[libx264 @ 0x55fcd450af80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x55fcd450af80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x55fcd450af80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_06.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  133 fps=0.0 q=31.0 size=       0KiB time=00:00:04.36 bitrate=   0.1kbits/s speed=8.73x elapsed=0:00:00.50    
frame=  286 fps=286 q=31.0 size=     256KiB time=00:00:09.53 bitrate= 220.0kbits/s speed=9.53x elapsed=0:00:01.00    
[out#0/mp4 @ 0x55fcd4519380] video:382KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.179881%
frame=  358 fps=302 q=-1.0 Lsize=     387KiB time=00:00:11.86 bitrate= 266.9kbits/s speed=  10x elapsed=0:00:01.18    
[libx264 @ 0x55fcd450af80] frame I:2     Avg QP:18.78  size: 18153
[libx264 @ 0x55fcd450af80] frame P:141   Avg QP:25.69  size:  2335
[libx264 @ 0x55fcd450af80] frame B:215   Avg QP:30.38  size:   116
[libx264 @ 0x55fcd450af80] consecutive B-frames:  0.6% 38.5% 58.7%  2.2%
[libx264 @ 0x55fcd450af80] mb I  I16..4: 63.1% 26.4% 10.5%
[libx264 @ 0x55fcd450af80] mb P  I16..4:  2.3%  1.0%  0.1%  P16..4:  2.9%  1.8%  0.8%  0.0%  0.0%    skip:91.1%
[libx264 @ 0x55fcd450af80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  2.0%  0.1%  0.0%  direct: 0.1%  skip:97.7%  L0: 2.8% L1:96.6% BI: 0.5%
[libx264 @ 0x55fcd450af80] 8x8 transform intra:28.3% inter:2.2%
[libx264 @ 0x55fcd450af80] coded y,uvDC,uvAC intra: 19.4% 38.5% 31.0% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x55fcd450af80] i16 v,h,dc,p: 49% 47%  4%  0%
[libx264 @ 0x55fcd450af80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  6% 69% 24%  0%  0%  0%  1%  0%  1%
[libx264 @ 0x55fcd450af80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 19% 28% 29%  2%  3%  3%  8%  2%  4%
[libx264 @ 0x55fcd450af80] i8c dc,h,v,p: 65% 23% 11%  1%
[libx264 @ 0x55fcd450af80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x55fcd450af80] kb/s:261.82
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=11.961,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_06.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x63c7c63527c0] video:0KiB audio:2060KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.003697%
size=    2061KiB time=00:00:11.96 bitrate=1411.3kbits/s speed= 647x elapsed=0:00:00.01    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, image2, from 'output/TrendDuniya_Long_2026-12-14_scenes/scene_07_frames/f_%04d.jpg':
  Duration: 00:00:18.08, start: 0.000000, bitrate: N/A
  Stream #0:0: Video: mjpeg (Baseline), yuvj420p(pc, bt470bg/unknown/unknown), 960x540 [SAR 1:1 DAR 16:9], 12 fps, 12 tbr, 12 tbn
Stream mapping:
  Stream #0:0 -> #0:0 (mjpeg (native) -> h264 (libx264))
Press [q] to stop, [?] for help
[swscaler @ 0x7b7c9c014280] deprecated pixel format used, make sure you did set range correctly
[libx264 @ 0x5a1a8fe3df80] using SAR=1/1
[libx264 @ 0x5a1a8fe3df80] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x5a1a8fe3df80] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x5a1a8fe3df80] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=25.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/scene_07.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0: Video: h264 (avc1 / 0x31637661), yuv420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn
    Metadata:
      encoder         : Lavc62.11.100 libx264
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
frame=  133 fps=0.0 q=31.0 size=       0KiB time=00:00:04.36 bitrate=   0.1kbits/s speed=8.73x elapsed=0:00:00.50    
frame=  283 fps=283 q=31.0 size=     256KiB time=00:00:09.36 bitrate= 223.9kbits/s speed=9.37x elapsed=0:00:01.00    
frame=  433 fps=289 q=31.0 size=     256KiB time=00:00:14.36 bitrate= 146.0kbits/s speed=9.58x elapsed=0:00:01.50    
[out#0/mp4 @ 0x5a1a8fe4c380] video:587KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.090864%
frame=  543 fps=297 q=-1.0 Lsize=     593KiB time=00:00:18.03 bitrate= 269.4kbits/s speed=9.86x elapsed=0:00:01.82    
[libx264 @ 0x5a1a8fe3df80] frame I:3     Avg QP:18.62  size: 20943
[libx264 @ 0x5a1a8fe3df80] frame P:214   Avg QP:25.52  size:  2329
[libx264 @ 0x5a1a8fe3df80] frame B:326   Avg QP:30.55  size:   118
[libx264 @ 0x5a1a8fe3df80] consecutive B-frames:  0.7% 38.3% 58.0%  2.9%
[libx264 @ 0x5a1a8fe3df80] mb I  I16..4: 61.4% 26.5% 12.1%
[libx264 @ 0x5a1a8fe3df80] mb P  I16..4:  2.2%  1.0%  0.1%  P16..4:  2.9%  1.8%  0.8%  0.0%  0.0%    skip:91.2%
[libx264 @ 0x5a1a8fe3df80] mb B  I16..4:  0.1%  0.0%  0.0%  B16..8:  2.1%  0.1%  0.0%  direct: 0.1%  skip:97.7%  L0: 3.6% L1:95.8% BI: 0.6%
[libx264 @ 0x5a1a8fe3df80] 8x8 transform intra:28.5% inter:2.3%
[libx264 @ 0x5a1a8fe3df80] coded y,uvDC,uvAC intra: 20.1% 39.2% 31.5% inter: 0.5% 1.0% 0.7%
[libx264 @ 0x5a1a8fe3df80] i16 v,h,dc,p: 49% 47%  4%  0%
[libx264 @ 0x5a1a8fe3df80] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  6% 69% 24%  0%  0%  0%  1%  0%  0%
[libx264 @ 0x5a1a8fe3df80] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 19% 28% 29%  2%  4%  3%  8%  2%  4%
[libx264 @ 0x5a1a8fe3df80] i8c dc,h,v,p: 65% 23% 11%  1%
[libx264 @ 0x5a1a8fe3df80] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x5a1a8fe3df80] kb/s:265.17
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'anoisesrc=color=pink:amplitude=0.05:duration=18.135,lowpass=f=700,volume=0.08':
  Duration: N/A, start: 0.000000, bitrate: 1536 kb/s
  Stream #0:0: Audio: pcm_f32le, 48000 Hz, mono, flt, 1536 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_f32le (native) -> pcm_s16le (native))
Press [q] to stop, [?] for help
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_07.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
    Metadata:
      encoder         : Lavc62.11.100 pcm_s16le
[out#0/wav @ 0x5918ed1847c0] video:0KiB audio:3124KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.002438%
size=    3124KiB time=00:00:18.13 bitrate=1411.2kbits/s speed= 697x elapsed=0:00:00.02    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
[mov,mp4,m4a,3gp,3g2,mj2 @ 0x5640e2100580] Auto-inserting h264_mp4toannexb bitstream filter
Input #0, concat, from 'output/TrendDuniya_Long_2026-12-14_scenes/video_concat.txt':
  Duration: N/A, start: 0.000000, bitrate: 262 kb/s
  Stream #0:0(und): Video: h264 (High) (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], 262 kb/s, 30 fps, 30 tbr, 15360 tbn
    Metadata:
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
      encoder         : Lavc62.11.100 libx264
Stream mapping:
  Stream #0:0 -> #0:0 (copy)
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14_scenes/joined_video.mp4':
  Metadata:
    encoder         : Lavf62.3.100
  Stream #0:0(und): Video: h264 (High) (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 262 kb/s, 30 fps, 30 tbr, 15360 tbn
    Metadata:
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
      encoder         : Lavc62.11.100 libx264
Press [q] to stop, [?] for help
[mov,mp4,m4a,3gp,3g2,mj2 @ 0x5640e2100580] Auto-inserting h264_mp4toannexb bitstream filter
    Last message repeated 6 times
[out#0/mp4 @ 0x5640e2181400] video:3660KiB audio:0KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.984650%
frame= 3441 fps=0.0 q=-1.0 Lsize=    3696KiB time=00:01:54.63 bitrate= 264.1kbits/s speed=2.48e+03x elapsed=0:00:00.04    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
[aist#0:0/pcm_s16le @ 0x61e4123c2400] Guessed Channel Layout: stereo
Input #0, concat, from 'output/TrendDuniya_Long_2026-12-14_scenes/sfx_concat.txt':
  Duration: N/A, start: 0.000000, bitrate: 1411 kb/s
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (copy)
Output #0, wav, to 'output/TrendDuniya_Long_2026-12-14_scenes/joined_sfx.wav':
  Metadata:
    ISFT            : Lavf62.3.100
  Stream #0:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
Press [q] to stop, [?] for help
[out#0/wav @ 0x61e4123c25c0] video:0KiB audio:19808KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.000385%
size=   19808KiB time=00:01:54.98 bitrate=1411.2kbits/s speed= 563x elapsed=0:00:00.20    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, lavfi, from 'sine=frequency=110:sample_rate=44100:duration=116.984':
  Duration: N/A, start: 0.000000, bitrate: 705 kb/s
  Stream #0:0: Audio: pcm_s16le, 44100 Hz, mono, s16, 705 kb/s
Stream mapping:
  Stream #0:0 -> #0:0 (pcm_s16le (native) -> mp3 (libmp3lame))
Press [q] to stop, [?] for help
Output #0, mp3, to 'output/TrendDuniya_Long_2026-12-14_scenes/ambient.mp3':
  Metadata:
    TSSE            : Lavf62.3.100
  Stream #0:0: Audio: mp3, 44100 Hz, stereo, fltp
    Metadata:
      encoder         : Lavc62.11.100 libmp3lame
size=    1280KiB time=00:01:27.17 bitrate= 120.3kbits/s speed= 174x elapsed=0:00:00.50    
[out#0/mp3 @ 0x5654f6d0b180] video:0KiB audio:1829KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 0.013458%
size=    1829KiB time=00:01:56.98 bitrate= 128.1kbits/s speed= 176x elapsed=0:00:00.66    
ffmpeg version 8.0.1-3ubuntu2 Copyright (c) 2000-2025 the FFmpeg developers
  built with gcc 15 (Ubuntu 15.2.0-13ubuntu3)
  configuration: --prefix=/usr --extra-version=3ubuntu2 --toolchain=hardened --libdir=/usr/lib/x86_64-linux-gnu --incdir=/usr/include/x86_64-linux-gnu --arch=amd64 --enable-gpl --disable-stripping --disable-pocketsphinx --disable-libcaca --disable-libmfx --disable-omx --enable-gnutls --enable-libaom --enable-libass --enable-libbs2b --enable-libcdio --enable-libcodec2 --enable-libdav1d --enable-libflite --enable-libfontconfig --enable-libfreetype --enable-libfribidi --enable-libglslang --enable-libgme --enable-libgsm --enable-libharfbuzz --enable-libmp3lame --enable-libmysofa --enable-libopenjpeg --enable-libopenmpt --enable-libopus --enable-librubberband --enable-libshine --enable-libsnappy --enable-libsoxr --enable-libspeex --enable-libtheora --enable-libtwolame --enable-libvidstab --enable-libvorbis --enable-libvpx --enable-libwebp --enable-libx265 --enable-libxml2 --enable-libxvid --enable-libzimg --enable-openal --enable-opencl --enable-opengl --disable-sndio --enable-libvpl --enable-libdc1394 --enable-libdrm --enable-libiec61883 --enable-chromaprint --enable-frei0r --enable-ladspa --enable-libbluray --enable-libdvdnav --enable-libdvdread --enable-libjack --enable-libjxl --enable-libpulse --enable-librabbitmq --enable-librist --enable-libsrt --enable-libssh --enable-libsvtav1 --enable-libx264 --enable-libzmq --enable-libzvbi --enable-lv2 --enable-sdl2 --enable-libplacebo --enable-librav1e --enable-librsvg --enable-shared
  libavutil      60.  8.100 / 60.  8.100
  libavcodec     62. 11.100 / 62. 11.100
  libavformat    62.  3.100 / 62.  3.100
  libavdevice    62.  1.100 / 62.  1.100
  libavfilter    11.  4.100 / 11.  4.100
  libswscale      9.  1.100 /  9.  1.100
  libswresample   6.  1.100 /  6.  1.100
Input #0, mov,mp4,m4a,3gp,3g2,mj2, from 'output/TrendDuniya_Long_2026-12-14_scenes/joined_video.mp4':
  Metadata:
    major_brand     : isom
    minor_version   : 512
    compatible_brands: isomiso2avc1mp41
    encoder         : Lavf62.3.100
  Duration: 00:01:54.70, start: 0.000000, bitrate: 263 kb/s
  Stream #0:0[0x1](und): Video: h264 (High) (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], 261 kb/s, 30 fps, 30 tbr, 15360 tbn (default)
    Metadata:
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
      encoder         : Lavc62.11.100 libx264
[mp3 @ 0x587791e80840] Estimating duration from bitrate, this may be inaccurate
Input #1, mp3, from 'output/long.mp3':
  Duration: 00:01:54.98, start: 0.000000, bitrate: 48 kb/s
  Stream #1:0: Audio: mp3 (mp3float), 24000 Hz, mono, fltp, 48 kb/s
[aist#2:0/pcm_s16le @ 0x587791e68500] Guessed Channel Layout: stereo
Input #2, wav, from 'output/TrendDuniya_Long_2026-12-14_scenes/joined_sfx.wav':
  Metadata:
    encoder         : Lavf62.3.100
  Duration: 00:01:54.98, bitrate: 1411 kb/s
  Stream #2:0: Audio: pcm_s16le ([1][0][0][0] / 0x0001), 44100 Hz, stereo, s16, 1411 kb/s
Input #3, mp3, from 'output/TrendDuniya_Long_2026-12-14_scenes/ambient.mp3':
  Metadata:
    encoder         : Lavf62.3.100
  Duration: 00:01:56.98, start: 0.025057, bitrate: 128 kb/s
  Stream #3:0: Audio: mp3 (mp3float), 44100 Hz, stereo, fltp, 128 kb/s, start 0.025057
    Metadata:
      encoder         : Lavc62.11
Stream mapping:
  Stream #1:0 (mp3float) -> volume:default
  Stream #2:0 (pcm_s16le) -> volume:default
  Stream #3:0 (mp3float) -> volume:default
  Stream #0:0 -> #0:0 (h264 (native) -> h264 (libx264))
  amix:default -> Stream #0:1 (aac)
Press [q] to stop, [?] for help
[aac @ 0x587792497400] Too many bits 6826.666667 > 6144 per frame requested, clamping to max
[libx264 @ 0x587791f6f600] using SAR=1/1
[libx264 @ 0x587791f6f600] using cpu capabilities: MMX2 SSE2Fast SSSE3 SSE4.2 AVX FMA3 BMI2 AVX2
[libx264 @ 0x587791f6f600] profile High, level 3.1, 4:2:0, 8-bit
[libx264 @ 0x587791f6f600] 264 - core 165 - H.264/MPEG-4 AVC codec - Copyleft 2003-2025 - http://www.videolan.org/x264.html - options: cabac=1 ref=1 deblock=1:0:0 analyse=0x3:0x113 me=hex subme=2 psy=1 psy_rd=1.00:0.00 mixed_ref=0 me_range=16 chroma_me=1 trellis=0 8x8dct=1 cqm=0 deadzone=21,11 fast_pskip=1 chroma_qp_offset=0 threads=6 lookahead_threads=2 sliced_threads=0 nr=0 decimate=1 interlaced=0 bluray_compat=0 constrained_intra=0 bframes=3 b_pyramid=2 b_adapt=1 b_bias=0 direct=1 weightb=1 open_gop=0 weightp=1 keyint=250 keyint_min=25 scenecut=40 intra_refresh=0 rc_lookahead=10 rc=crf mbtree=1 crf=24.0 qcomp=0.60 qpmin=0 qpmax=69 qpstep=4 ip_ratio=1.40 aq=1:1.00
Output #0, mp4, to 'output/TrendDuniya_Long_2026-12-14.mp4':
  Metadata:
    major_brand     : isom
    minor_version   : 512
    compatible_brands: isomiso2avc1mp41
    encoder         : Lavf62.3.100
  Stream #0:0(und): Video: h264 (avc1 / 0x31637661), yuvj420p(pc, bt470bg/unknown/unknown, progressive), 1280x720 [SAR 1:1 DAR 16:9], q=2-31, 30 fps, 15360 tbn (default)
    Metadata:
      encoder         : Lavc62.11.100 libx264
      handler_name    : VideoHandler
      vendor_id       : [0][0][0][0]
    Side data:
      cpb: bitrate max/min/avg: 0/0/0 buffer size: 0 vbv_delay: N/A
  Stream #0:1: Audio: aac (LC) (mp4a / 0x6134706D), 24000 Hz, mono, fltp, 144 kb/s
    Metadata:
      encoder         : Lavc62.11.100 aac
frame=  127 fps=0.0 q=30.0 size=       0KiB time=00:00:04.09 bitrate=   0.1kbits/s speed=8.14x elapsed=0:00:00.50    
frame=  270 fps=269 q=30.0 size=     256KiB time=00:00:08.93 bitrate= 234.8kbits/s speed= 8.9x elapsed=0:00:01.00    
frame=  413 fps=275 q=30.0 size=     512KiB time=00:00:13.70 bitrate= 306.2kbits/s speed=9.11x elapsed=0:00:01.50    
frame=  558 fps=278 q=30.0 size=     768KiB time=00:00:18.53 bitrate= 339.5kbits/s speed=9.25x elapsed=0:00:02.00    
frame=  700 fps=280 q=30.0 size=     768KiB time=00:00:23.21 bitrate= 271.1kbits/s speed=9.27x elapsed=0:00:02.50    
frame=  844 fps=281 q=30.0 size=    1024KiB time=00:00:27.90 bitrate= 300.6kbits/s speed=9.29x elapsed=0:00:03.00    
frame=  989 fps=282 q=30.0 size=    1280KiB time=00:00:32.93 bitrate= 318.4kbits/s speed= 9.4x elapsed=0:00:03.50    
frame= 1132 fps=283 q=30.0 size=    1536KiB time=00:00:37.66 bitrate= 334.1kbits/s speed= 9.4x elapsed=0:00:04.00    
frame= 1279 fps=284 q=30.0 size=    1792KiB time=00:00:42.28 bitrate= 347.2kbits/s speed=9.38x elapsed=0:00:04.50    
frame= 1420 fps=284 q=30.0 size=    2048KiB time=00:00:47.10 bitrate= 356.2kbits/s speed=9.41x elapsed=0:00:05.00    
frame= 1561 fps=284 q=30.0 size=    2048KiB time=00:00:51.92 bitrate= 323.1kbits/s speed=9.43x elapsed=0:00:05.50    
frame= 1702 fps=283 q=30.0 size=    2304KiB time=00:00:56.57 bitrate= 333.6kbits/s speed=9.42x elapsed=0:00:06.00    
frame= 1844 fps=283 q=30.0 size=    2560KiB time=00:01:01.35 bitrate= 341.8kbits/s speed=9.43x elapsed=0:00:06.50    
frame= 1989 fps=284 q=30.0 size=    2816KiB time=00:01:05.92 bitrate= 350.0kbits/s speed=9.41x elapsed=0:00:07.00    
frame= 2129 fps=284 q=30.0 size=    3072KiB time=00:01:10.90 bitrate= 355.0kbits/s speed=9.44x elapsed=0:00:07.50    
frame= 2277 fps=284 q=30.0 size=    3328KiB time=00:01:15.83 bitrate= 359.5kbits/s speed=9.47x elapsed=0:00:08.00    
frame= 2420 fps=284 q=30.0 size=    3328KiB time=00:01:20.60 bitrate= 338.3kbits/s speed=9.47x elapsed=0:00:08.50    
frame= 2563 fps=285 q=30.0 size=    3584KiB time=00:01:25.20 bitrate= 344.6kbits/s speed=9.46x elapsed=0:00:09.00    
frame= 2686 fps=283 q=30.0 size=    3840KiB time=00:01:29.46 bitrate= 351.6kbits/s speed=9.41x elapsed=0:00:09.50    
frame= 2835 fps=283 q=30.0 size=    4096KiB time=00:01:34.43 bitrate= 355.3kbits/s speed=9.43x elapsed=0:00:10.01    
frame= 2976 fps=283 q=30.0 size=    4352KiB time=00:01:38.81 bitrate= 360.8kbits/s speed= 9.4x elapsed=0:00:10.51    
frame= 3123 fps=284 q=30.0 size=    4608KiB time=00:01:44.03 bitrate= 362.9kbits/s speed=9.45x elapsed=0:00:11.01    
frame= 3267 fps=284 q=30.0 size=    4608KiB time=00:01:48.86 bitrate= 346.7kbits/s speed=9.46x elapsed=0:00:11.51    
frame= 3413 fps=284 q=30.0 size=    4864KiB time=00:01:53.96 bitrate= 349.6kbits/s speed=9.49x elapsed=0:00:12.01    
[mp4 @ 0x587791f6ec80] Starting second pass: moving the moov atom to the beginning of the file
[out#0/mp4 @ 0x587791e35580] video:3777KiB audio:1293KiB subtitle:0KiB other streams:0KiB global headers:0KiB muxing overhead: 1.705324%
frame= 3441 fps=285 q=-1.0 Lsize=    5156KiB time=00:01:54.63 bitrate= 368.5kbits/s speed= 9.5x elapsed=0:00:12.06    
[libx264 @ 0x587791f6f600] frame I:14    Avg QP:15.28  size: 20529
[libx264 @ 0x587791f6f600] frame P:1405  Avg QP:22.01  size:  2371
[libx264 @ 0x587791f6f600] frame B:2022  Avg QP:28.85  size:   122
[libx264 @ 0x587791f6f600] consecutive B-frames:  4.2% 36.0% 49.1% 10.7%
[libx264 @ 0x587791f6f600] mb I  I16..4: 72.7% 15.7% 11.6%
[libx264 @ 0x587791f6f600] mb P  I16..4:  2.4%  0.7%  0.1%  P16..4:  3.0%  1.8%  0.9%  0.0%  0.0%    skip:91.0%
[libx264 @ 0x587791f6f600] mb B  I16..4:  0.0%  0.0%  0.0%  B16..8:  2.1%  0.1%  0.0%  direct: 0.1%  skip:97.6%  L0:10.7% L1:88.4% BI: 0.9%
[libx264 @ 0x587791f6f600] 8x8 transform intra:20.7% inter:1.7%
[libx264 @ 0x587791f6f600] coded y,uvDC,uvAC intra: 20.0% 42.6% 31.7% inter: 0.5% 1.1% 0.6%
[libx264 @ 0x587791f6f600] i16 v,h,dc,p: 56% 39%  5%  0%
[libx264 @ 0x587791f6f600] i8 v,h,dc,ddl,ddr,vr,hd,vl,hu:  5% 65% 28%  0%  0%  0%  1%  0%  1%
[libx264 @ 0x587791f6f600] i4 v,h,dc,ddl,ddr,vr,hd,vl,hu: 20% 28% 30%  2%  3%  3%  8%  2%  5%
[libx264 @ 0x587791f6f600] i8c dc,h,v,p: 63% 25% 12%  1%
[libx264 @ 0x587791f6f600] Weighted P-Frames: Y:0.0% UV:0.0%
[libx264 @ 0x587791f6f600] kb/s:269.68
[aac @ 0x587792497400] Qavg: 65429.785
Traceback (most recent call last):

========== TREND DUNIYA AI ==========

1. Trending topics...
RSS: Top News
RSS: Technology & AI
RSS: Entertainment
RSS: Sports
RSS: Education
RSS: Science & Facts
Selected: Top News - WhatsApp, इंस्टाग्राम-फेसबुक डाउन, Meta प्लेटफॉर्म्स के इस्तेमाल में यूजर्स को आ रही दिक्कत - Jagran
  File "/home/runner/work/trendduniya-ai/trendduniya-ai/main.py", line 693, in <module>
    main()
  File "/home/runner/work/trendduniya-ai/trendduniya-ai/main.py", line 666, in main
    short_id = upload_video(
               ^^^^^^^^^^^^^
  File "/home/runner/work/trendduniya-ai/trendduniya-ai/main.py", line 563, in upload_video
    status, response = request.next_chunk()
                       ^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/googleapiclient/_helpers.py", line 130, in positional_wrapper
2. Gemini scripts...
Gemini gemini-3.8-flash attempt 1/3
3. Short video: voice, free visuals, motion, captions...
Hindi female presenter voice created: output/short.mp3
Scene 1: no suitable moving clip; will create labelled general simulation
Scene 2: no suitable moving clip; will create labelled general simulation
Scene 3: no suitable moving clip; will create labelled general simulation
Scene 4: no suitable moving clip; will create labelled general simulation
Scene 5: no suitable moving clip; will create labelled general simulation
Scene 1/5 | type=general | visual=labelled simulation | SFX=generated general
Scene 2/5 | type=general | visual=labelled simulation | SFX=generated general
Scene 3/5 | type=general | visual=labelled simulation | SFX=generated general
Scene 4/5 | type=general | visual=labelled simulation | SFX=generated general
Scene 5/5 | type=general | visual=labelled simulation | SFX=generated general
Topic-based video created: output/TrendDuniya_Short_2026-12-14.mp4
4. Long video: voice, free visuals, motion, captions...
Hindi female presenter voice created: output/long.mp3
Scene 1: no suitable moving clip; will create labelled general simulation
Scene 2: no suitable moving clip; will create labelled general simulation
Scene 3: no suitable moving clip; will create labelled general simulation
Scene 4: no suitable moving clip; will create labelled general simulation
Scene 5: no suitable moving clip; will create labelled general simulation
Scene 6: no suitable moving clip; will create labelled general simulation
Scene 7: no suitable moving clip; will create labelled general simulation
Scene 8: no suitable moving clip; will create labelled general simulation
Scene 1/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 2/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 3/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 4/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 5/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 6/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 7/8 | type=general | visual=labelled simulation | SFX=generated general
Scene 8/8 | type=general | visual=labelled simulation | SFX=generated general
Topic-based video created: output/TrendDuniya_Long_2026-12-14.mp4
5. Connecting YouTube...
6. Uploading Short...

PROCESS FAILED: <HttpError 400 when requesting None returned "The user has exceeded the number of videos they may upload.". Details: "[{'message': 'The user has exceeded the number of videos they may upload.', 'domain': 'youtube.video', 'reason': 'uploadLimitExceeded'}]">
    return wrapped(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/hostedtoolcache/Python/3.11.18/x64/lib/python3.11/site-packages/googleapiclient/http.py", line 1136, in next_chunk
    raise ResumableUploadError(resp, content)
googleapiclient.errors.ResumableUploadError: <HttpError 400 when requesting None returned "The user has exceeded the number of videos they may upload.". Details: "[{'message': 'The user has exceeded the number of videos they may upload.', 'domain': 'youtube.video', 'reason': 'uploadLimitExceeded'}]">
Process completed with exit code 1.