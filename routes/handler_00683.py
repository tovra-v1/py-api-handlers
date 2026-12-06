from flask import redirect, url_for, request, make_response, render_template
from helpers.utils import escape_for_html

def init(app):

	@app.route('/api/xpathi-01/Handler00683', methods=['GET'])
	def Handler00683_get():
		return Handler00683_post()

	@app.route('/api/xpathi-01/Handler00683', methods=['POST'])
	def Handler00683_post():
		RESPONSE = ""

		param = request.args.get("Handler00683")
		if not param:
			param = ""

		import configparser
		
		bar = 'safe!'
		conf99784 = configparser.ConfigParser()
		conf99784.add_section('section99784')
		conf99784.set('section99784', 'keyA-99784', 'a_Value')
		conf99784.set('section99784', 'keyB-99784', param)
		bar = conf99784.get('section99784', 'keyA-99784')

		import lxml.etree
		import helpers.utils

		try:
			fd = open(f'{helpers.utils.RES_DIR}/employees.xml', 'rb')
			root = lxml.etree.parse(fd)
			query = f'/Employees/Employee[@emplid=\'{bar.replace('\'', '&apos;')}\']'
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

