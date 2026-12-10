# Notes

1. Fixed experience parsing to use the minimum accepted years.
2. Made city normalization case-insensitive.
3. Fixed duplicate detection across capitalization differences.
4. Added city-based job filtering.
5. Added role keyword search.
6. Added fresher-only filtering.
7. Created a FastAPI GET /jobs endpoint.
8. Added newest-first sorting using posted_on.
9. Kept all original tests unchanged.
10. Removed incorrect last-number experience parsing logic.
