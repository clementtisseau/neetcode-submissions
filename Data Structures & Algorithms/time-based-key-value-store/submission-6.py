class TimeMap:

    def __init__(self):
        self._dict = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        x = self._dict.setdefault(key, [[], []])
        x[0].append(value)
        x[1].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key in self._dict:
            ts_last_set = self._dict[key][1][-1]
            ts_first_set = self._dict[key][1][0]            # ts_last_set >= ts_first_set
            n_ts = len(self._dict[key][1])
            if timestamp >= ts_last_set:                    # timestamp >= ts_last_set >= ts_first_set
                idx_ts_last_set = n_ts - 1
                return self._dict[key][0][idx_ts_last_set]
            elif timestamp < ts_first_set:                  # ts_last_set >= ts_first_set > timestamp
                return ""
            else:                                           # ts_last_set > timestamp >= ts_first_set
                lo, hi = 0, n_ts-1
                while lo<hi:
                    mid = (lo+hi)//2
                    if self._dict[key][1][mid] == timestamp:    # we return mid
                        return self._dict[key][0][mid]
                    elif self._dict[key][1][mid] > timestamp:   # we need to find a lower index
                        hi = mid-1
                    else:   
                        if self._dict[key][1][mid+1] > timestamp:
                            return self._dict[key][0][mid]
                        else:
                            lo = mid + 1
                return self._dict[key][0][(lo+hi)//2]
        else:
            return ""
