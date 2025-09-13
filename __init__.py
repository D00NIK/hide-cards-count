from aqt import gui_hooks, reviewer

def onRender(webContent,context):
   if type(context) is reviewer.ReviewerBottomBar:
      webContent.body = webContent.body + '<style> .stattxt { display: none; } </style>'

gui_hooks.webview_will_set_content.append(onRender)