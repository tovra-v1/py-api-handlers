from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xxe-00/Handler00850', methods=['GET'])
	def Handler00850_get():
		return Handler00850_post()

	@app.route('/api/xxe-00/Handler00850', methods=['POST'])
	def Handler00850_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_query_parameter("Handler00850")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf21609 = configparser.ConfigParser()
		conf21609.add_section('section21609')
		conf21609.set('section21609', 'keyA-21609', 'a_Value')
		conf21609.set('section21609', 'keyB-21609', param)
		bar = conf21609.get('section21609', 'keyA-21609')

		import xml.dom.minidom
		import xml.sax.handler

		try:
			parser = xml.sax.make_parser()
			# all features are disabled by default

			doc = xml.dom.minidom.parseString(bar, parser)

			out = ''
			processing = [doc.documentElement]
			while processing:
				e = processing.pop(0)
				if e.nodeType == xml.dom.Node.TEXT_NODE:
					out += e.data
				else:
					processing[:0] = e.childNodes

			RESPONSE += (
				f'Your XML doc results are: <br>{escape_for_html(out)}'
			)
		except:
			RESPONSE += (
				f'There was an error reading your XML doc:<br>{escape_for_html(bar)}'
			)

		return RESPONSE

