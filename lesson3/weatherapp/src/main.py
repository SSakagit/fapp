import os
import flet as ft
import requests


def main(page: ft.Page):
  page.title = "週間天気予報"
  page.padding = 0

  #上の青いバー
  page.appbar = ft.AppBar(
      leading=ft.Icon(ft.Icons.WB_SUNNY),
      title=ft.Text("天気予報"),
      bgcolor=ft.Colors.INDIGO_900,
      color=ft.Colors.WHITE,
  )

  #天気カードを並べる箱
  weather_cards = ft.Row(wrap=True, spacing=15, run_spacing=15)
  #天気カードの画像の辞書
  TELOPS = {"100": "100","101": "101","102": "102","103": "102","104": "104","105": "104","106": "102","107": "102","108": "102","110": "110","111": "110","112": "112","113": "112","114": "112","115": "115","116": "115","117": "115","118": "112","119": "112","120": "102","121": "102","122": "112","123": "100","124": "100","125": "112","126": "112","127": "112","128": "112","130": "100","131": "100","132": "101","140": "102","160": "104","170": "104","181": "115",
            "200": "200","201": "201","202": "202","203": "202","204": "204","205": "204","206": "202","207": "202","208": "202","209": "200","210": "210","211": "210","212": "212","213": "212","214": "212","215": "215","216": "215","217": "215","218": "212","219": "212","220": "202","221": "202","222": "212","223": "201","224": "212","225": "212","226": "212","228": "215","229": "215","230": "215","231": "200","240": "202","250": "204","260": "204","270": "204","281": "215",
            "300": "300","301": "301","302": "302","303": "303","304": "300","306": "300","308": "308","309": "303","311": "311","313": "313","314": "314","315": "314","316": "311","317": "313","320": "311","321": "313","322": "303","323": "311","324": "311","325": "311","326": "314","327": "314","328": "300","329": "300","340": "400","350": "300","361": "411","371": "413",
            "400": "400","401": "401","402": "402","403": "403","405": "400","406": "406","407": "406","409": "403","411": "411","413": "413","414": "414","420": "411","421": "413","422": "414","423": "414","425": "400","426": "400","427": "400","450": "400",} 
  

  #地域がクリックされたときに動く関数
  def fetch_weather(e):
    area_code = e.control.data
    #十勝の場合→釧路・根室・十勝
    if area_code == "014030":
      area_code = "014100"
    #奄美の場合→鹿児島
    elif area_code == "460040" :
      area_code = "460100"

    
    weather_url = (
        f"https://www.jma.go.jp/bosai/forecast/data/forecast/{area_code}.json"
    )
    weather_data = requests.get(weather_url).json()

    weather_cards.controls.clear()

    weekly = weather_data[1]
    dates = weekly["timeSeries"][0]["timeDefines"]
    codes = weekly["timeSeries"][0]["areas"][0]["weatherCodes"]
    temps_min = weekly["timeSeries"][1]["areas"][0]["tempsMin"]
    temps_max = weekly["timeSeries"][1]["areas"][0]["tempsMax"]

    for i in range(len(dates)):
      date_str = dates[i][:10]
      raw_code = codes[i]
      svg_code = TELOPS.get(raw_code, f"{raw_code[0]}00")
      t_min = temps_min[i] if temps_min[i] != "" else "-"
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
                  ft.Image(src=f"weather/{svg_code}.svg", width=60, height=60),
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
      weather_cards.controls.append(card)

    page.update()

  #全国の地域リストを取得
  url = "http://www.jma.go.jp/bosai/common/const/area.json"
  area_data = requests.get(url).json()

  menu_items = []
  for center_code, center_info in area_data["centers"].items():
    prefecture_tiles = []
    for office_code in center_info["children"]:
      if office_code in area_data["offices"]:
        office_name = area_data["offices"][office_code]["name"]
        prefecture_tiles.append(
            ft.ListTile(
                title=ft.Text(office_name, color=ft.Colors.WHITE),
                subtitle=ft.Text(office_code, color=ft.Colors.WHITE),
                data=office_code,
                on_click=fetch_weather,
            )
        )

    menu_items.append(
        ft.ExpansionTile(
            title=ft.Text(center_info["name"], color=ft.Colors.WHITE),
            subtitle=ft.Text(center_code, color=ft.Colors.WHITE),
            controls=prefecture_tiles,
        )
    )

  #左側メニュー
  sidebar = ft.Container(
      width=250,
      bgcolor=ft.Colors.BLUE_GREY_700,
      content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=menu_items),
  )

  #右側エリア
  weather_area = ft.Container(
      expand=True,
      bgcolor=ft.Colors.BLUE_GREY_100,
      padding=20,
      content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=[weather_cards]),
  )

  #画面に追加
  page.add(ft.Row(expand=True, spacing=0, controls=[sidebar, weather_area]))


if __name__ == "__main__":
  ft.run(main, assets_dir="assets")