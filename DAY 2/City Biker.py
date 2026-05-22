def highestAltitude(n, arr):
    altitude = 0
    max_altitude = 0
    
    for gain in arr:
        altitude += gain
        if altitude > max_altitude:
            max_altitude = altitude
    
    return max_altitude

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = highestAltitude(n, arr)
    print(result)