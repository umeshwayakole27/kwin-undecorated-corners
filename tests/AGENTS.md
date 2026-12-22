# Eligibility tests

Use an unpatched upstream checkout as the argument to tests/run.sh. Test the
actual hasEffect implementation, with mock window and config methods only.
Keep decorated windows excluded even with legacy forced inclusions. Test both
paint and non-paint paths. A passing C++ fixture says nothing about the shader,
KWin ABI or a real Wayland login. Verify those separately.
