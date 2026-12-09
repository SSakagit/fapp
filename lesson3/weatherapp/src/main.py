import flet as ft
import requests


def main(page: ft.Page):
  page.title = "週間天気予報"
  page.padding = 0

  url = "http://www.jma.go.jp/bosai/common/const/area.json"
  area_data = requests.get(url).json()
  weather_cards = ft.Row(wrap=True,spacing=15, run_spacing=15, expand=True)
  def fetch_weather(e):
    area_code = e.control.data
    weather_url = (f"https://www.jma.go.jp/bosai/forecast/data/forecast/{area_code}.json")
    weather_data = requests.get(weather_url).json()

    weather_cards.controls.clear()
    weekly = weather_data[1]
    dates = weekly["timeSeries"][0]["timeDefines"]
    codes = weekly["timeSeries"][0]["areas"][0]["weatherCodes"]
    temps_min = weekly["timeSeries"][1]["areas"][0]["tempsMin"]
    temps_max = weekly["timeSeries"][1]["areas"][0]["tempsMax"]

    for i in range(len(dates)):
        date_str = dates[i][:10]
        code = codes[i]
        t_min = temps_min[i] if temps_min [i] != "" else "-"
        t_max = temps_max[i] if temps_max[i] != "" else "-"
        card = ft.Container(
          width=160,
          padding=15,
          bgcolor=ft.Colors.WHITE,
          border_radius=10,
          content=ft.Column(
              horizontal_alignment=ft.CrossAxisAlignment.CENTER,
              controls=[
                  ft.Text(date_str, weight=ft.FontWeight.BOLD),
                  ft.Image(src=f"weather/{code}.svg", width=60, height=60),
                  ft.Row(
                      alignment=ft.MainAxisAlignment.CENTER,
                      controls=[
                          ft.Text(f"{t_min}℃", color=ft.Colors.BLUE),
                          ft.Text("/"),
                          ft.Text(f"{t_max}℃", color=ft.Colors.RED),
                      ],
                  ),
              ],
          ),
      )


    w_t =weather_cards.controls.append

    page.update()

    area_url = "http://www.jma.go.jp/bosai/common/const/area.json"
    area_data = requests.get(area_url).json()

    menu_items = []

    for center_code, center_info in area_data["centers"].items():
        prefecture_tiles = []
    # その地方に含まれる都道府県ごとにループ
        for office_code in center_info["children"]:
            if office_code in area_data["offices"]:
                office_name = area_data["offices"][office_code]["name"]
                prefecture_tiles.append(
                    ft.ListTile(
                        title=ft.Text(office_name, color=ft.Colors.WHITE),
                        subtitle=ft.Text(office_code, color=ft.Colors.WHITE70),
                        data=office_code,  # ★ここに地域コードを隠しておく！
                        on_click=fetch_weather,
                    )
                )

        menu_items.append(
            ft.ExpansionTile(
                title=ft.Text(center_info["name"], color=ft.Colors.WHITE),
                subtitle=ft.Text(center_code, color=ft.Colors.WHITE70),
                controls=prefecture_tiles,
            )
        )

  # 左側メニューの箱
    sidebar = ft.Container(
        width=250,
        bgcolor=ft.Colors.BLUE_GREY_700,
        content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=menu_items),
    )

  # 右側エリアの箱（★ポイント①で用意したお皿をここに置く）
    weather_area = ft.Container(
        expand=True,
        bgcolor=ft.Colors.BLUE_GREY_100,
        padding=20,
        content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=[weather_cards]),
    )

    page.add(ft.Row(expand=True, spacing=0, controls=[sidebar, weather_area]))
    
        

  #上の青いバー
  page.appbar = ft.AppBar(
      leading=ft.Icon(ft.Icons.WB_SUNNY),
      title=ft.Text("天気予報"),
      bgcolor=ft.Colors.INDIGO_900,
      color=ft.Colors.WHITE,
  )

  # 2. 左側のメニュー（仮のデータで見た目を作る）
  sidebar = ft.Container(
      width=250,
      bgcolor=ft.Colors.BLUE_GREY_700,
      content=ft.Column(
          scroll=ft.ScrollMode.AUTO,
          controls=[
              ft.ExpansionTile(
                  title=ft.Text("関東甲信地方", color=ft.Colors.WHITE),
                  subtitle=ft.Text("010300", color=ft.Colors.WHITE),
                  controls=[
                      ft.ListTile(
                          title=ft.Text("埼玉県", color=ft.Colors.WHITE),
                          subtitle=ft.Text(
                              "110000", color=ft.Colors.WHITE
                          ),
                          on_click=lambda e: fetch_weather(e),
                      ),
                      ft.ListTile(
                          title=ft.Text("東京都", color=ft.Colors.WHITE),
                          subtitle=ft.Text(
                              "130000", color=ft.Colors.WHITE
                          ),
                          data="130000",
                          on_click=lambda e: fetch_weather(e),
                          
                      ),
                  ],
              )
          ],
      ),
  )

  # 3. 右側の天気表示エリア（仮のカード1枚）
  weather_area = ft.Container(
      expand=True,
      bgcolor=ft.Colors.BLUE_GREY_100,
      padding=20,
      content=ft.Row(
          wrap=True,
          controls=[
              ft.Container(
                  width=160,
                  padding=15,
                  bgcolor=ft.Colors.WHITE,
                  border_radius=10,
                  content=ft.Column(
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                      controls=[
                          ft.Text("2026-12-09", weight=ft.FontWeight.BOLD),
                          ft.Image(src=f"weather/100.svg", width=60,height=60,),
                          ft.Text("晴れ"),
                          ft.Text("5℃ / 14℃"),
                      ],
                  ),
              )
          ],
      ),
  )

  # 4. 画面に追加（これが重要！）
  page.add(ft.Row(expand=True, spacing=0, controls=[sidebar, weather_area]))


if __name__ == "__main__":
  ft.run(main)