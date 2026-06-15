class Movie:
    def __init__(self, title, director, actor, year, rating):
        """
        title   : tên phim (str)          - vd: "CHARLIE'S ANGELS"
        director: đạo diễn (Elizabeth Banks) hoặc danh sách đạo diễn
        actor   : danh sách diễn viên chính (list hoặc str phân cách dấu phẩy)
        year    : năm phát hành (int)      - vd: 2019
        rating  : điểm đánh giá (float)   - vd: 4.5
        """
        self.title    = title

        # Chấp nhận cả str lẫn list cho director
        if isinstance(director, str):
            self.director = [d.strip() for d in director.split(',')]
        else:
            self.director = list(director)

        # Chấp nhận cả str lẫn list cho actor
        if isinstance(actor, str):
            self.actor = [a.strip() for a in actor.split(',')]
        else:
            self.actor = list(actor)

        self.year   = int(year)
        self.rating = float(rating)

    # ----------------------------------------------------------------
    # read(): trả về tuple 2 phần tử
    #   [0] = số lượng đạo diễn
    #   [1] = số lượng diễn viên
    # ----------------------------------------------------------------
    def read(self):
        return (len(self.director), len(self.actor))

    # ----------------------------------------------------------------
    # __str__(): mô tả phim theo định dạng yêu cầu
    # Ví dụ: "Những thiên thần của Charlie sản xuất năm 2019
    #          có điểm đánh giá là 4.5"
    # ----------------------------------------------------------------
    def __str__(self):
        return (f"Những thiên thần của {self.title} "
                f"sản xuất năm {self.year} "
                f"có điểm đánh giá là {self.rating}")


# ================================================================
# KIỂM THỬ
# ================================================================
if __name__ == "__main__":
    # Tạo đối tượng Movie theo dữ liệu đề bài
    phim = Movie(
        title    = "CHARLIE'S ANGELS",
        director = "Elizabeth Banks",
        actor    = "Kristen Stewart, Naomi Scott, Ella Balinska",
        year     = 2019,
        rating   = 4.5
    )

    print("=== Thông tin phim ===")
    print(f"Tên phim  : {phim.title}")
    print(f"Đạo diễn  : {phim.director}")
    print(f"Diễn viên : {phim.actor}")
    print(f"Năm SX    : {phim.year}")
    print(f"Điểm đánh giá: {phim.rating}")

    print("\n=== read() ===")
    so_dao_dien, so_dien_vien = phim.read()
    print(f"Số đạo diễn : {so_dao_dien}")
    print(f"Số diễn viên: {so_dien_vien}")

    print("\n=== __str__() ===")
    print(phim)