2026-12-14T05:58:21.4621895Z ##[group]Run python main.py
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
Traceback (most recent call last):

  File "/home/runner/work/trendduniya-ai/trendduniya-ai/main.py", line 648, in <module>
========== TREND DUNIYA AI ==========
    main()
  File "/home/runner/work/trendduniya-ai/trendduniya-ai/main.py", line 605, in main
    short_video, short_description = process_video(
                                     ^^^^^^^^^^^^^^
  File "/home/runner/work/trendduniya-ai/trendduniya-ai/main.py", line 575, in process_video
    asyncio.run(make_voice(data["narration"], audio))
                ^^^^^^^^^^
NameError: name 'make_voice' is not defined

1. Trending topics...
RSS: Top News
RSS: Technology & AI
RSS: Entertainment
RSS: Sports
RSS: Education
RSS: Science & Facts
Selected: Top News - WhatsApp, इंस्टाग्राम-फेसबुक डाउन, Meta प्लेटफॉर्म्स के इस्तेमाल में यूजर्स को आ रही दिक्कत - Jagran
2. Gemini scripts...
Gemini gemini-3.8-flash attempt 1/3
3. Short video: voice, free visuals, motion, captions...

PROCESS FAILED: name 'make_voice' is not defined
Process completed with exit code 1.