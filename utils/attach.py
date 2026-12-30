import allure

from allure_commons.types import AttachmentType


def screenshot(driver):
    png = driver.get_screenshot_as_png()
    allure.attach(body=png, attachment_type=AttachmentType.PNG, name="PNG")


def console_logs(driver):
    log = "".join(f'{text}\n' for text in driver.execute("getLog", {'type': 'browser'}))
    allure.attach(log, 'browser_logs', AttachmentType.TEXT, '.log')


def page_source(driver):
    html = driver.page_source
    allure.attach(html, 'page_source', AttachmentType.HTML, '.html')


def screencast(driver):
    video_url = "https://selenoid.qa.guru/video/" + driver.session_id + ".mp4"
    html = (
        "<html><body><video width='100%' height='100%' controls autoplay><source "
        "src='" + video_url + "' type='video/mp4'></video></body></html>"
    )
    allure.attach(html, 'video_' + driver.session_id, AttachmentType.HTML, '.html')
