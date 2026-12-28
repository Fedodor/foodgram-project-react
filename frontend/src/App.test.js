import { afterEach, expect, test } from '@rstest/core'
import { cleanup, render, screen } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import App from './App'

afterEach(cleanup)

test('anonymous visitors are redirected from the cart to sign in', () => {
  render(<MemoryRouter initialEntries={['/cart']}><App /></MemoryRouter>)
  expect(screen.getByRole('heading', { name: 'Войти на сайт' })).toBeTruthy()
  expect(screen.getByLabelText('Пароль').type).toBe('password')
  expect(document.title).toBe('Войти на сайт')
})
