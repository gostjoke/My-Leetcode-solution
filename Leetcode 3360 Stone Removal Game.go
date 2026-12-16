// 2026/12/15
func canAliceWin(n int) bool {
	switch {
	case n < 10:
		return false
	case n < 19:
		return true
	case n < 27:
		return false
	case n < 34:
		return true
	case n < 40:
		return false
	case n < 45:
		return true
	case n < 49:
		return false
	case n < 52:
		return true
	default:
		return false
	}
}
