"""Xếp đánh giá theo số sao giảm dần, giữ thứ tự gửi khi bằng sao."""


def sort_reviews(reviews):
    """Trả về list mới bằng Insertion sort ổn định."""
    result = reviews.copy()
    for i in range(1, len(result)):
        current = result[i]
        j = i - 1
        while j >= 0 and result[j][1] < current[1]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def sort_reviews_v2(reviews):
    """Gom đánh giá vào 5 nhóm sao, giữ thứ tự trong từng nhóm."""
    buckets = [[] for _ in range(6)]
    for review in reviews:
        buckets[review[1]].append(review)
    result = []
    for stars in range(5, 0, -1):
        result.extend(buckets[stars])
    return result


if __name__ == "__main__":
    reviews = [("DG01", 5), ("DG02", 3), ("DG03", 4), ("DG04", 2)]
    print(sort_reviews(reviews))
    print(sort_reviews_v2(reviews))
