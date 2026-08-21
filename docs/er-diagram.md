# ER Diagram (Mermaid)
```mermaid
erDiagram
USER ||--o{ BOOKING : creates
DESTINATION ||--o{ TOUR_PACKAGE : contains
TOUR_PACKAGE ||--o{ ITINERARY : has
TOUR_PACKAGE ||--o{ BOOKING : receives
BOOKING ||--o{ TRAVELER : includes
HOTEL ||--o{ ROOM : has
ROOM ||--o{ HOTEL_RESERVATION : reserved
BOOKING ||--o{ HOTEL_RESERVATION : has
TOUR_PACKAGE ||--o{ ACTIVITY : includes
GUIDE ||--o{ PACKAGE_GUIDE : assigned
TOUR_PACKAGE ||--o{ PACKAGE_GUIDE : uses
BOOKING ||--o{ PAYMENT : paid_by
BOOKING ||--o{ CANCELLATION : may_have
BOOKING ||--o| REVIEW : reviewed
USER ||--o{ REVIEW : writes
TOUR_PACKAGE ||--o{ REVIEW : receives
USER ||--o{ NOTIFICATION : receives
```
