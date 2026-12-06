from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-00/Handler00297', methods=['GET'])
	def Handler00297_get():
		return Handler00297_post()

	@app.route('/api/xpathi-00/Handler00297', methods=['POST'])
	def Handler00297_post():
		RESPONSE = ""

		import helpers.separate_request
		
		wrapped = helpers.separate_request.request_wrapper(request)
		param = wrapped.get_form_parameter("Handler00297")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf10061 = configparser.ConfigParser()
		conf10061.add_section('section10061')
		conf10061.set('section10061', 'keyA-10061', 'a-Value')
		conf10061.set('section10061', 'keyB-10061', param)
		bar = conf10061.get('section10061', 'keyB-10061')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = '/Employees/Employee[@emplid=\'' + bar + '\']'

			nodes = root.xpath(query)
			node_strings = []
			for node in nodes:
				node_strings.append(' '.join([e.text for e in node]))

			RESPONSE += (
				f'Your XPATH query results are: <br>[ {', '.join(node_strings)} ]'
			)
		except:
			RESPONSE += (
				f'Error parsing XPath Query: \'{escape_for_html(query)}\''
			)

		return RESPONSE

