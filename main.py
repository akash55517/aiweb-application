name: Build APK
on: [push, workflow_dispatch]
jobs:
  build:
    runs-on: ubuntu-22.04
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: "3.11"
      - uses: actions/setup-java@v5
        with:
          distribution: temurin
          java-version: "17"
      - run: |
          sudo apt-get update
          sudo apt-get install -y zip unzip autoconf automake libtool libtool-bin libltdl-dev pkg-config zlib1g-dev libncurses5-dev libffi-dev libssl-dev cmake
      - run: pip install buildozer "cython<3.1" setuptools
      - run: test -f main.py || { echo "main.py is missing from the repository root"; exit 1; }
      - run: buildozer -v android debug
      - uses: actions/upload-artifact@v6
        with:
          name: interview-prep-apk
          path: bin/*.apk
