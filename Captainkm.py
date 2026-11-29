def calculate_fare(distance_to_client, trip_distance, rate_per_km=5, min_fare=10):
total_distance = distance_to_client + trip_distance
total_price = total_distance * rate_per_km
return max(total_price, min_fare)
dist_client = float(input("المسافة للعميل: "))
dist_trip = float(input("مسافة الرحلة: "))
final_price = calculate_fare(dist_client, dist_trip)
print(f"إجمالي الأجرة المستحقة: {final_price} جنيه")
